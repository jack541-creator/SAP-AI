import pyautogui as gui

# GUI LOCATIONS
loc = {
	"action": {
		"roll": gui.Point(x=102, y=722),
		"end_turn": gui.Point(x=102, y=722),
		"sell": gui.Point(x=900, y=711) 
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
gui.PAUSE = 0


# Perform end turn action
def end_turn():
	gui.click(x=loc["action"]["end_turn"].x, y=loc["action"]["end_turn"].y)

# Perform roll action
def roll():
	gui.click(x=loc["action"]["roll"].x, y=loc["action"]["roll"].y)

def drag(init_pos, pos):
	gui.moveTo(init_pos.x, init_pos.y)
	gui.dragTo(pos.x, init_pos.y, 0.15, button="left")

# Moves an owned pet from one teem slot to another
def move(init_pos, pos):
	drag(loc["team"][init_pos], loc["team"][pos])

# Purchases pet or food from store and places on slot.
def purchase(store_pos, team_pos):
	gui.moveTo(loc["store"][store_pos].x, y=loc["store"][store_pos].y)
	gui.dragTo(x=loc["team"][team_pos].x, y=loc["team"][team_pos].y, duration=0.2, button="left")

# Performs a click on the main screen to change application focus
def focus_screen():
	gui.click(x=100, y=264)


focus_screen()
purchase(0, 0)
#purchase(1, 1)
#roll()
#end_turn()
