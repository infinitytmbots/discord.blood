// A Discord on this computer: the gateway, and the few requests that a small bot makes. It plays the traffic in
// traffic.json at a chosen speed, checks that the bot has handled every event, and times its answers.
package main

import (
	"crypto/tls"
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"log"
	"math/rand/v2"
	"net/http"
	"os"
	"sort"
	"strconv"
	"strings"
	"sync"
	"sync/atomic"
	"time"

	"github.com/gorilla/websocket"
)

const botID = 1100000000000000001

var (
	servers = flag.Int("servers", 90000, "how many servers the bot is in")
	shards  = flag.Int("shards", 66, "how many connections the bot should open")
	trusted = flag.String("ca", "/certs/ca.pem", "where to write the certificate that the bot must trust")
	profile = flag.String("traffic", "traffic.json", "events per second by name")
)

type traffic struct {
	Events map[string]float64 `json:"events_per_second"`
}

// One connection of the bot.
type shard struct {
	mu   sync.Mutex
	conn *websocket.Conn
	seq  int
	buf  []byte
}

func (s *shard) dispatch(name string, write func(o *out)) error {
	s.mu.Lock()
	defer s.mu.Unlock()
	s.seq++
	o := out{s.buf[:0]}
	o.s(`{"t":"`).s(name).s(`","s":`).n(s.seq).s(`,"op":0,"d":`)
	write(&o)
	o.s(`}`)
	s.buf = o.b
	sentBytes.Add(int64(len(o.b)))
	sentFrames.Add(1)
	return s.conn.WriteMessage(websocket.TextMessage, o.b)
}

func (s *shard) plain(text string) {
	s.mu.Lock()
	defer s.mu.Unlock()
	s.conn.WriteMessage(websocket.TextMessage, []byte(text))
}

var (
	live       = map[int]*shard{}
	liveMu     sync.Mutex
	started    time.Time // the bot's first request
	startOnce  sync.Once
	sentBytes  atomic.Int64
	sentFrames atomic.Int64
	loginNote  atomic.Value

	kinds   []string
	weights []float64

	// How many events of each kind have been sent, to compare with what the bot has counted.
	sent   = map[string]*atomic.Int64{}
	asked  = map[string]chan answer{}
	askMu  sync.Mutex
	number atomic.Int64
	extra  sync.Map // requests that this program doesn't know
	logins atomic.Int64
)

type answer struct {
	at      time.Time
	content string
}

func main() {
	flag.Parse()
	guildBase = uint64(110_000_000_000 / *shards) * uint64(*shards)
	var t traffic
	text, err := os.ReadFile(*profile)
	if err == nil {
		err = json.Unmarshal(text, &t)
	}
	if err != nil {
		log.Fatal(err)
	}
	for k := range t.Events {
		if k != "INTERACTION_CREATE" { // these are sent on purpose, to time the answers
			kinds = append(kinds, k)
		}
	}
	sort.Strings(kinds)
	sum := 0.0
	for _, k := range kinds {
		sum += t.Events[k]
		weights = append(weights, sum)
		sent[k] = &atomic.Int64{}
	}
	http.HandleFunc("/control/loaded", loaded)
	http.HandleFunc("/control/replay", replay)
	http.HandleFunc("/control/flood", flood)
	http.HandleFunc("/control/verify", verify)
	http.HandleFunc("/control/sizes", sizesOfEvents)
	own, err := certificate(*trusted)
	if err != nil {
		log.Fatal(err)
	}
	// Discord itself, under its own names. The bot's container finds this program there.
	discord := &http.Server{Addr: ":443", TLSConfig: &tls.Config{Certificates: []tls.Certificate{own}}, Handler: http.HandlerFunc(func(w http.ResponseWriter, q *http.Request) {
		if websocket.IsWebSocketUpgrade(q) {
			gateway(w, q)
		} else {
			rest(w, q)
		}
	})}
	go func() { log.Fatal(discord.ListenAndServeTLS("", "")) }()
	log.Fatal(http.ListenAndServe(":8080", nil))
}

func rest(w http.ResponseWriter, q *http.Request) {
	startOnce.Do(func() { started = time.Now() })
	body, _ := io.ReadAll(q.Body)
	path := q.URL.Path
	if i := strings.Index(path, "/api/"); i == 0 {
		path = path[4:]
		if parts := strings.SplitN(path, "/", 3); len(parts) == 3 && strings.HasPrefix(parts[1], "v") {
			path = "/" + parts[2]
		}
	}
	w.Header().Set("Content-Type", "application/json")
	switch {
	case strings.HasPrefix(path, "/interactions/"):
		token := strings.Split(path, "/")[3]
		var reply struct {
			Data struct{ Content string }
		}
		content := ""
		if json.Unmarshal(body, &reply) == nil && reply.Data.Content != "" {
			content = reply.Data.Content
		} else {
			// Discordeno may send a form.
			content = string(body)
		}
		askMu.Lock()
		c := asked[token]
		delete(asked, token)
		askMu.Unlock()
		if c == nil {
			note("a second answer to an interaction")
		} else {
			c <- answer{time.Now(), content}
		}
		w.WriteHeader(204)
	case path == "/gateway/bot":
		fmt.Fprintf(w, `{"url":"wss://gateway.discord.gg","shards":%d,"session_start_limit":{"total":1000,"remaining":1000,"reset_after":0,"max_concurrency":%d}}`, *shards, *shards)
	case path == "/gateway":
		fmt.Fprint(w, `{"url":"wss://gateway.discord.gg"}`)
	case path == "/users/@me":
		w.Write(botUser())
	case path == "/applications/@me" || path == "/oauth2/applications/@me":
		fmt.Fprintf(w, `{"id":"%d","name":"bench","icon":null,"description":"","bot_public":true,"bot_require_code_grant":false,"verify_key":"","flags":565248,"team":null,"summary":"","hook":true}`, uint64(botID))
	default:
		note(q.Method + " " + path)
		w.WriteHeader(404)
		w.Write([]byte(`{"message":"Unknown","code":0}`))
	}
}

func botUser() []byte {
	o := out{}
	o.user(rand.New(rand.NewPCG(1, 1)), botID, true)
	return o.b
}

func note(what string) {
	n, _ := extra.LoadOrStore(what, &atomic.Int64{})
	n.(*atomic.Int64).Add(1)
}

func gateway(w http.ResponseWriter, q *http.Request) {
	up := websocket.Upgrader{CheckOrigin: func(*http.Request) bool { return true }, WriteBufferSize: 64 << 10}
	if q.URL.Query().Get("compress") != "" {
		note("asked for compression: " + q.URL.Query().Get("compress"))
	}
	conn, err := up.Upgrade(w, q, nil)
	if err != nil {
		note("connection failed: " + err.Error())
		return
	}
	s := &shard{conn: conn}
	s.plain(`{"t":null,"s":null,"op":10,"d":{"heartbeat_interval":41250,"_trace":["[]"]}}`)
	for {
		_, text, err := conn.ReadMessage()
		if err != nil {
			note("a connection ended")
			return
		}
		var m struct {
			Op int
			D  json.RawMessage
		}
		if json.Unmarshal(text, &m) != nil {
			note("sent something that isn't JSON")
			continue
		}
		switch m.Op {
		case 1:
			s.plain(`{"t":null,"s":null,"op":11,"d":null}`)
		case 2:
			var d struct {
				Shard      [2]int
				Intents    int
				Compress   bool
				Properties json.RawMessage
			}
			json.Unmarshal(m.D, &d)
			if d.Shard[1] == 0 {
				d.Shard[1] = 1
			}
			loginNote.Store(fmt.Sprintf("intents %d, compress %v, shards %d", d.Intents, d.Compress, d.Shard[1]))
			logins.Add(1)
			go s.login(d.Shard[0], d.Shard[1])
		case 6:
			note("resumed")
			s.plain(`{"t":null,"s":null,"op":9,"d":false}`)
		default:
			note("op " + strconv.Itoa(m.Op))
		}
	}
}

func (s *shard) login(id, total int) {
	s.dispatch("READY", func(o *out) {
		o.s(`{"v":10,"user":`)
		o.b = append(o.b, botUser()...)
		o.s(`,"user_settings":{},"session_type":"normal","session_id":"`).n(id).s(`abcdef","resume_gateway_url":"wss://gateway.discord.gg","relationships":[],"private_channels":[],"presences":[],"guild_join_requests":[],"geo_ordered_rtc_regions":["frankfurt"],"auth":{},"application":{"id":`).id(botID).s(`,"flags":565248},"shard":[`).n(id).s(`,`).n(total).s(`],"guilds":[`)
		for g := id; g < *servers; g += total {
			if g != id {
				o.s(`,`)
			}
			o.s(`{"unavailable":true,"id":`).id(guildID(g)).s(`}`)
		}
		o.s(`]}`)
	})
	for g := id; g < *servers; g += total {
		if s.dispatch("GUILD_CREATE", func(o *out) { guildCreate(o, g) }) != nil {
			return
		}
	}
	liveMu.Lock()
	live[id] = s
	liveMu.Unlock()
}

// Sends /ping on a shard. The answer comes through the channel.
func ping(s *shard, g int, r *rand.Rand) (time.Time, chan answer) {
	token := fmt.Sprintf("aW50ZXJhY3Rpb246MTIzNDU2Nzg5MDEyMzQ1Njc4OTA6%08d", number.Add(1))
	c := make(chan answer, 1)
	askMu.Lock()
	asked[token] = c
	askMu.Unlock()
	at := time.Now()
	s.dispatch("INTERACTION_CREATE", func(o *out) { interaction(o, r, g, token, at) })
	return at, c
}

func all() []*shard {
	liveMu.Lock()
	defer liveMu.Unlock()
	if len(live) != *shards {
		return nil
	}
	list := make([]*shard, *shards)
	for i, s := range live {
		list[i] = s
	}
	return list
}

// Asks every shard, and waits for the answers. When they are here, the bot has read all that was sent before.
func settled(list []*shard) error {
	r := rand.New(rand.NewPCG(3, 3))
	waiting := []chan answer{}
	for i, s := range list {
		_, c := ping(s, i, r)
		waiting = append(waiting, c)
	}
	end := time.After(15 * time.Minute)
	for _, c := range waiting {
		select {
		case <-c:
		case <-end:
			return fmt.Errorf("the bot didn't answer on every shard")
		}
	}
	return nil
}

func loaded(w http.ResponseWriter, _ *http.Request) {
	end := time.Now().Add(20 * time.Minute)
	for all() == nil {
		if logins.Load() == 0 && time.Until(end) < 18*time.Minute {
			http.Error(w, "the bot didn't log in", 500)
			return
		}
		if time.Now().After(end) {
			http.Error(w, "the bot didn't connect every shard", 500)
			return
		}
		time.Sleep(20 * time.Millisecond)
	}
	if err := settled(all()); err != nil {
		http.Error(w, err.Error(), 500)
		return
	}
	show(w, map[string]any{"seconds": time.Since(started).Seconds(), "megabytes": float64(sentBytes.Load()) / 1e6, "login": loginNote.Load(), "logins": logins.Load()})
}

func show(w http.ResponseWriter, x any) { json.NewEncoder(w).Encode(x) }

func pick(r *rand.Rand) string {
	x := r.Float64() * weights[len(weights)-1]
	return kinds[sort.SearchFloat64s(weights, x)]
}

// Some servers are much busier than others.
func busy(r *rand.Rand) *rand.Zipf { return rand.NewZipf(r, 1.1, 200, uint64(*servers-1)) }

func number_(q *http.Request, key string, otherwise float64) float64 {
	if x, err := strconv.ParseFloat(q.URL.Query().Get(key), 64); err == nil {
		return x
	}
	return otherwise
}

// Plays the traffic at `rate` events per second, at random moments like the real one, with `pings` commands per second.
func replay(w http.ResponseWriter, q *http.Request) {
	rate, seconds, pings := number_(q, "rate", 93), number_(q, "seconds", 60), number_(q, "pings", 5)
	list := all()
	r := rand.New(rand.NewPCG(5, uint64(rate)))
	where := busy(r)
	begin, next := time.Now(), 0.0
	events, bytes := 0, sentBytes.Load()
	var mu sync.Mutex
	var times []float64
	var wait sync.WaitGroup
	lost, late := 0, 0.0
	for {
		next += r.ExpFloat64() / (rate + pings)
		if next > seconds {
			break
		}
		if d := time.Until(begin.Add(time.Duration(next * float64(time.Second)))); d > 0 {
			time.Sleep(d)
		} else {
			late = max(late, -d.Seconds())
		}
		g := int(where.Uint64())
		if r.Float64()*(rate+pings) < pings {
			at, c := ping(list[g%*shards], g, r)
			wait.Add(1)
			go func() {
				defer wait.Done()
				select {
				case a := <-c:
					mu.Lock()
					times = append(times, float64(a.at.Sub(at).Microseconds())/1000)
					mu.Unlock()
				case <-time.After(30 * time.Second):
					mu.Lock()
					lost++
					mu.Unlock()
				}
			}()
			continue
		}
		kind := pick(r)
		if err := list[g%*shards].dispatch(kind, func(o *out) { event(o, r, kind, g, time.Now()) }); err != nil {
			http.Error(w, "a connection broke: "+err.Error(), 500)
			return
		}
		sent[kind].Add(1)
		events++
	}
	took := time.Since(begin).Seconds()
	wait.Wait()
	sort.Float64s(times)
	at := func(p float64) float64 {
		if len(times) == 0 {
			return 0
		}
		return times[min(len(times)-1, int(p*float64(len(times))))]
	}
	show(w, map[string]any{"events": events, "seconds": took, "kilobytes_per_event": float64(sentBytes.Load()-bytes) / 1000 / float64(events+len(times)), "answers": len(times), "lost": lost, "median_ms": at(0.5), "p99_ms": at(0.99), "worst_ms": at(1), "generator_late_ms": late * 1000})
}

// Sends `events` as fast as the bot reads them. The clock stops when every shard has answered a command that came
// after its last event.
func flood(w http.ResponseWriter, q *http.Request) {
	list, each := all(), int(number_(q, "events", 500000)) / *shards
	begin := time.Now()
	var wait sync.WaitGroup
	var broken atomic.Int64
	for i, s := range list {
		wait.Add(1)
		go func() {
			defer wait.Done()
			r := rand.New(rand.NewPCG(number_seed(q), uint64(i)))
			where := busy(r)
			for range each {
				// The nearest server that belongs to this shard.
				g := int(where.Uint64())
				g = g - g%*shards + i
				if g >= *servers {
					g -= *shards
				}
				kind := pick(r)
				if s.dispatch(kind, func(o *out) { event(o, r, kind, g, time.Now()) }) != nil {
					broken.Add(1)
					return
				}
				sent[kind].Add(1)
			}
		}()
	}
	wait.Wait()
	written := time.Since(begin).Seconds()
	if broken.Load() > 0 {
		http.Error(w, "connections broke", 500)
		return
	}
	if err := settled(list); err != nil {
		http.Error(w, err.Error(), 500)
		return
	}
	took := time.Since(begin).Seconds()
	show(w, map[string]any{"events": each * *shards, "seconds": took, "written_after": written, "events_per_second": float64(each**shards) / took})
}

func number_seed(q *http.Request) uint64 { return uint64(number_(q, "seed", 1)) }

// What every bot counts. They have no use for the other kinds, which are 8% of the traffic.
var counted = []string{"MESSAGE_CREATE", "MESSAGE_UPDATE", "MESSAGE_DELETE", "GUILD_MEMBER_UPDATE", "VOICE_STATE_UPDATE",
	"MESSAGE_REACTION_ADD", "GUILD_AUDIT_LOG_ENTRY_CREATE"}

// What is wrong with a bot's answer, such as `MESSAGE_CREATE=5 MESSAGE_UPDATE=2 ..`. A kind that it leaves out is, too.
func differences(content string, sent func(string) int64) []string {
	has := map[string]string{}
	for _, part := range strings.Fields(content) {
		if name, count, ok := strings.Cut(part, "="); ok {
			has[name] = count
		}
	}
	wrong := []string{}
	for _, name := range counted {
		if count, ok := has[name]; !ok {
			wrong = append(wrong, fmt.Sprintf("%s: sent %d, and the bot doesn't say how many it handled", name, sent(name)))
		} else if strconv.FormatInt(sent(name), 10) != count {
			wrong = append(wrong, fmt.Sprintf("%s: sent %d, handled %s", name, sent(name), count))
		}
	}
	return wrong
}

// Compares what the bot has counted with what was sent.
func verify(w http.ResponseWriter, _ *http.Request) {
	r := rand.New(rand.NewPCG(9, 9))
	content, wrong := "", []string{}
	for range 40 {
		_, c := ping(all()[0], 0, r)
		content = (<-c).content
		wrong = differences(content, func(name string) int64 { return sent[name].Load() })
		if len(wrong) == 0 {
			break
		}
		time.Sleep(250 * time.Millisecond) // some may still be on their way
	}
	unknown := map[string]int64{}
	extra.Range(func(k, v any) bool { unknown[k.(string)] = v.(*atomic.Int64).Load(); return true })
	show(w, map[string]any{"counted": content, "wrong": wrong, "other_requests": unknown})
}

// How large the events are, to compare them with real ones.
func sizesOfEvents(w http.ResponseWriter, _ *http.Request) {
	r := rand.New(rand.NewPCG(2, 2))
	where := busy(r)
	total, by, count := 0, map[string]int{}, map[string]int{}
	for range 200_000 {
		k := pick(r)
		o := out{}
		event(&o, r, k, int(where.Uint64()), time.Now())
		if !json.Valid(o.b) {
			http.Error(w, "not JSON: "+string(o.b), 500)
			return
		}
		total += len(o.b)
		by[k] += len(o.b)
		count[k]++
	}
	mean := map[string]int{}
	for k := range by {
		mean[k] = by[k] / count[k]
	}
	guilds, channels, roles, emojis := 0, 0, 0, 0
	for g := 0; g < *servers; g += 10 {
		o := out{}
		guildCreate(&o, g)
		if !json.Valid(o.b) {
			http.Error(w, "not JSON: "+string(o.b), 500)
			return
		}
		s := sizesOf(g)
		guilds += len(o.b)
		channels += s.channels
		roles += s.roles
		emojis += s.emojis
	}
	n := (*servers + 9) / 10
	show(w, map[string]any{"mean_event_bytes": total / 200_000, "by_kind": mean, "mean_server_bytes": guilds / n, "mean_channels": channels / n, "mean_roles": roles / n, "mean_emojis": emojis / n})
}
