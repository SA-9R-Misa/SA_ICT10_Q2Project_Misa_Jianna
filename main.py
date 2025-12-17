from pyscript import display, document

# Define club information using dictionaries
club_info = {
            "tennis": {
                "name": "Tennis Club",
                "description": "Bringing players together through competitive play and a shared love of tennis.",
                "meeting_time": "Wednesday 1:00 - 3:00 PM",
                "location": "Maple Court Tennis Club, Lakeside",
                "coach": "Mrs. Katigbak",
                "members": 10,
                "category": "Sports",
                "contact": "085639"
            },
            "swimming": {
                "name": "Swimming Club",
                "description": "A friendly club offering swimming for fitness, recreation, and competitive excellence.",
                "meeting_time": "Friday 2:00 - 4:30 PM",
                "location": "Lakeside Aquatic Complex",
                "coach": "Mr. Delgado",
                "members": 18,
                "category": "Sports",
                "contact": "853987"
            },
            "soccer": {
                "name": "Soccer Club",
                "description": "A community-driven soccer club dedicated to developing skills.",
                "meeting_time": "Tuesday 3:30 - 5:30 PM",
                "location": "Summit Football Field",
                "coach": "Mr. Recto",
                "members": 25,
                "category": "Sports",
                "contact": "576098"
            },
            "cheering": {
                "name": "Cheering Club",
                "description": "A club committed to fun, skill development, and inspiring school or community pride.",
                "meeting_time": "Wednesday 3:30 - 5:00 PM",
                "location": "Brookefield Recreation Hall",
                "coach": "Ms. Vivas",
                "members": 30,
                "category": "Sports",
                "contact": "063689"
            },
            "baseball": {
                "name": "Baseball Club",
                "description": "Dedicated to building strong players, and strong teams through baseball.",
                "meeting_time": "Monday 2:00 - 4:30 PM",
                "location": "Brookeside Baseball Complex",
                "coach": "Mr. Mariano",
                "members": 25,
                "category": "Sports",
                "contact": "548209"
            },
            "": {
                "name": "",
                "description": "",
                "meeting_time": "",
                "location": "",
                "coach": "",
                "members": "",
                "category": "",
                "contact": ""
            }
        }
        
def show_club_info(e):
    document.getElementById('club-info').innerHTML = " "
    selected_club = document.getElementById("club-select").value
    info = club_info.get(selected_club, club_info[""])
            
    output = f"""
            {info['name']}
            Description:{info['description']}
            Meeting Time: {info['meeting_time']}
            Location: {info['location']}
            Coach: {info['coach']}
            Number of Members: {info['members']}
            Category: {info['category']}
            Contact: {info['contact']}
            """
    display(output, target="club-info")