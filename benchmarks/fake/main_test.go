package main

import "testing"

func TestDifferences(t *testing.T) {
	all := "MESSAGE_CREATE=5 MESSAGE_UPDATE=5 MESSAGE_DELETE=5 GUILD_MEMBER_UPDATE=5 VOICE_STATE_UPDATE=5 MESSAGE_REACTION_ADD=5"
	five := func(string) int64 { return 5 }
	for answer, want := range map[string]int{
		all + " GUILD_AUDIT_LOG_ENTRY_CREATE=5": 0,
		all + " GUILD_AUDIT_LOG_ENTRY_CREATE=4": 1,
		all:                                     1,
		"MESSAGE_CREATE":                        7,
		"":                                      7,
	} {
		if got := differences(answer, five); len(got) != want {
			t.Errorf("%q: %v", answer, got)
		}
	}
}
