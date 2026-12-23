#!/usr/bin/env python3
"""Choose a deterministic, original story prompt for the current day."""

import argparse
import datetime as dt
import json
from pathlib import Path


STORIES = [
    ("The Umbrella at Closing Time", "A night-shift shopkeeper finds the same red umbrella left outside his closed store every rainy evening, and finally meets the person who has been leaving it.") ,
    ("The Tea Stall Photograph", "A tea seller discovers an old photograph tucked beneath a glass counter and helps a customer return it to the family she lost touch with years ago."),
    ("The Blue Bicycle", "A school caretaker repairs a forgotten blue bicycle and learns why a quiet child stopped riding it after moving to town."),
    ("The Window with the Light", "A retired nurse notices a light switching on every night in an empty house and discovers a neighbor quietly keeping an old promise."),
    ("The Missing Lunchbox", "A bus conductor finds a child's lunchbox left on the last bus and spends one evening tracing the small kindness that can return it home."),
    ("The Last Library Card", "A librarian prepares to close a nearly empty reading room when an overdue library card brings two estranged friends back to the same table."),
    ("The Platform Photograph", "A railway porter recognizes a young man's face in a decades-old station photograph and helps him understand the father he never knew."),
    ("The Voice Note", "A woman receives a voice note recorded by her late father months earlier and decides to visit the ordinary places he loved one last time."),
    ("The Red Sweater", "A tailor keeps repairing one red sweater for a customer who never comes to collect it, until a child arrives with the missing story."),
    ("The Empty Seat", "On a crowded intercity bus, a driver protects an empty seat every evening for a passenger who once changed the course of his life."),
    ("The Rain Ledger", "A municipal clerk finds a notebook recording every flood in the neighborhood and uses it to reconnect an old couple separated by a misunderstanding."),
    ("The Corner Bakery", "A baker who never speaks about his past receives an order for the same birthday cake every year from someone he thought had forgotten him."),
    ("The Borrowed Radio", "A mechanic repairs a radio that plays only one station and hears a request that sends him looking for the person who made it decades ago."),
    ("The Night Guard's Garden", "A night guard tends a tiny garden behind an office tower and discovers that the anonymous person watering it has been watching over him too."),
    ("The Letter in the Coat", "A dry cleaner finds an undelivered letter in an old coat pocket and must decide whether returning it will heal a family or reopen an old wound."),
    ("The Streetlight Repair", "A young electrician keeps fixing one broken streetlight because an elderly resident waits beneath it each night for a son who is finally coming home."),
    ("The Photograph Booth", "A passport photographer meets a couple who keep taking pictures together but never smile, and learns the quiet reason behind their annual ritual."),
    ("The Boatman and the Bell", "A boatman hears a temple bell from across the river after many silent years and rows through the fog to deliver a message of forgiveness."),
    ("The Unclaimed Suitcase", "A railway clerk opens an unclaimed suitcase after six months and finds ordinary objects that lead him to an extraordinary reunion."),
    ("The Morning Newspaper", "A paper carrier notices one home receiving two newspapers and uncovers a gentle ritual between a widower and the daughter who cannot yet come home."),
    ("The Red Ticket", "A cinema usher finds an old ticket inside a seat and invites the woman who bought it to watch the final screening of the theater's last night."),
    ("The Borrowed Scarf", "A woman returns a borrowed scarf twenty years late and finds that its owner has been waiting for more than the scarf."),
    ("The Clockmaker's Window", "A clockmaker repairs a stopped wall clock for a stranger and realizes the time frozen on it marks the day he lost his closest friend."),
    ("The Quiet Passenger", "A taxi driver recognizes a passenger who never speaks and takes a longer route so they can both gather courage for a difficult goodbye."),
    ("The Mango Tree", "Two neighbors argue over a mango tree until a storm reveals the reason their fathers planted it together."),
    ("The Evening Class", "A retired teacher begins a free evening class for one student and slowly discovers the student is teaching her how to begin again."),
    ("The Key under the Flowerpot", "A delivery worker finds a spare key under a flowerpot and returns it to the elderly woman who has been leaving small thank-you notes for strangers."),
    ("The Old Cinema Poster", "A poster artist restores a faded film poster and uncovers a dedication that reunites two people who never got to see the movie together."),
    ("The Station Master's Tea", "A station master offers tea to a regular traveler who never boards a train, and learns that waiting can sometimes be its own destination."),
    ("The Unfinished Song", "A wedding musician hears an unfinished melody in a village courtyard and completes it with the person who wrote the first verse."),
    ("The Bench by the River", "A woman sits on the same river bench every Sunday until a stranger joins her with a letter addressed to someone she has not seen since childhood."),
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", default=dt.date.today().isoformat())
    parser.add_argument("--brief", default="")
    parser.add_argument("--title", default="")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    day = dt.date.fromisoformat(args.date)
    default_title, default_brief = STORIES[day.timetuple().tm_yday % len(STORIES)]
    data = {
        "title": args.title.strip() or default_title,
        "brief": args.brief.strip() or default_brief,
        "date": day.isoformat(),
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(data))


if __name__ == "__main__":
    main()
