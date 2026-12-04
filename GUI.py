import pyautogui as gui

# GUI LOCATIONS
loc = {
	"action": {
		"roll": gui.Point(x=100, y=720),
		"end_turn": gui.Point(x=1225, y=720),
		"sell": gui.Point(x=900, y=720),
		"confirm_end_turn": gui.Point(x=880, y=400)
	},
	"team": {
		0: gui.Point(x=274, y=264),
		1: gui.Point(x=372, y=264),
		2: gui.Point(x=474, y=264),
		3: gui.Point(x=572, y=264),
		4: gui.Point(x=683, y=264)
	},
	"store": {
		0: gui.Point(x=278, y=475),
		1: gui.Point(x=375, y=475),
		2: gui.Point(x=480, y=475)
	}
}

# GUI ACTIONS
gui.PAUSE = .5


# Perform end turn action
def end_turn():
	gui.click(x=loc["action"]["end_turn"].x, y=loc["action"]["end_turn"].y)
	gui.click(x=loc["action"]["confirm_end_turn"].x, y=loc["action"]["confirm_end_turn"].y)

# Perform roll action
def roll():
	gui.click(x=loc["action"]["roll"].x, y=loc["action"]["roll"].y)

def drag(init_pos, pos):
	gui.moveTo(init_pos.x, init_pos.y)
	gui.dragTo(pos.x, pos.y, 0.3, button="left")

# Moves an owned pet from one teem slot to another
def move(init_pos, pos):
	drag(loc["team"][init_pos], loc["team"][pos])

# Purchases pet or food from store and places on slot.
def purchase(store_pos, team_pos):
	drag(loc["store"][store_pos], loc["team"][team_pos])

# Performs a click on the main screen to change application focus
def focus_screen():
	gui.click(x=100, y=264)

#print(gui.position())

focus_screen()
purchase(0, 0)
purchase(1, 1)
roll()
purchase(0,2)
end_turn()
