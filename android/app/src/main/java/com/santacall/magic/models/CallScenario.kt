package com.santacall.magic.models

data class CallScenario(
    val id: String,
    val title: String,
    val desc: String,
    val category: String,
    val audio: String
) {
    companion object {
        fun getDefaultScenarios(): List<CallScenario> = listOf(
            CallScenario(
                id = "interactive_call",
                title = "Interactive Call (4-Turn Dialogue)",
                desc = "Santa rings, verifies child identity, praises good habits, and asks for dream gift",
                category = "praise",
                audio = "santa_turn1_opening.mp3"
            ),
            CallScenario(
                id = "happy_birthday",
                title = "Happy Birthday from North Pole",
                desc = "Santa marks child's birthday on North Pole calendar with magical blessings",
                category = "special",
                audio = "santa_scenario_birthday.mp3"
            ),
            CallScenario(
                id = "gentle_discipline",
                title = "Good Behavior & Listening",
                desc = "Santa gently reminds child to listen to parents and keep their special promise",
                category = "discipline",
                audio = "santa_scenario_discipline.mp3"
            ),
            CallScenario(
                id = "christmas_eve_flight",
                title = "Christmas Eve Sleigh Flight",
                desc = "Santa and Rudolph flying through starry skies delivering holiday gifts",
                category = "flight",
                audio = "santa_scenario_eve.mp3"
            )
        )
    }
}
