#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review (make.fun, program/v1).

Gate: /output/entry.txt must be UTF-8 text, 1-200 characters, one line.
Judge: pairwise, biggest laugh; appraisal voice, specific care detail
(watering / light / yellowing / absence), flat corporate vocabulary,
fresh twist over obvious leaf/water puns, petty grievances welcome.

Candidates drafted and scored (appraisal voice / specific detail /
twist / freshness, each /5):
 1. Meets expectations: watered me twice, apologized once, left for
    Lisbon for 19 days - my yellowing was not a pivot, it was a
    resignation letter.                                  4/4/4/4
 2. Rating: Needs Improvement. You rotate the Wi-Fi router for better
    signal but haven't turned me toward the window since March.
                                                         4/4/3/4
 3. Exceeds expectations in apologies; below in follow-through. You
    said 'sorry, buddy' to a brown leaf, then booked another long
    weekend.                                             5/3/3/4
 4. Strength: enthusiasm in week one. Area for growth: remembering I
    exist in weeks two through fifty-two. Recommend replacement by a
    fake plant.                                          4/3/4/3
 5. You water the fake succulent on your desk daily and ask why I look
    tired. Performance plan effective immediately; the fake one gets
    my bonus.                                            4/4/5/5
 6. Overall: 2/5. Moved me to 'bright indirect light' (a bathroom with
    no window), then praised my resilience in front of guests.
                                                         5/5/3/4
 7. Attendance: yours, poor. You left a Post-it saying 'water me' on my
    pot, then watered the Post-it's corner and left for ten days.
                                                         4/5/4/4
 8. Communication: strong. You talk to me while drunk, confess
    everything, then ignore my one request - water - for a fortnight.
                                                         4/4/4/4
 9. Q3 highlight: you Googled 'why are leaves yellow' over my body,
    nodded, and bought a second plant to replace me while I watched.
                                                         4/5/5/4
10. Meets some expectations: repotted me once, into a pot with no
    drainage, so now I drown on schedule instead of thirsting off it.
                                                         4/5/4/4
11. Core competency: buying plants. Development area: the part after
    buying plants. I am your fourth 'low-maintenance' hire this year.
                                                         5/3/5/5
12. You mist my leaves for Instagram, then forget my roots for a month
    - excellent personal brand, terrible manager.       3/4/4/4
13. Rating: 1/5. You set a watering reminder, snoozed it 43 times, then
    told guests I'm 'dramatic' for drooping in August heat.
                                                         5/5/3/4
14. Positive: finally learned my name (monstera). Negative: learned it
    from the tag on my replacement, which you placed in my light.
                                                         4/4/5/4
15. You water me only when guests visit, so I've learned to perform
    wellness for an audience of people who also won't save me.
                                                         3/4/4/5
16. Strengths: new pot, new soil, big speech. Weaknesses: all delivered
    at my funeral - I was crisp by the time you noticed.
                                                         4/4/4/4
17. Exceeds expectations at delegating: left me with your neighbour,
    who overwatered me, so now two managers have failed me differently.
                                                         5/4/4/4
18. Annual review: promoted the cactus for 'independence' after
    neglecting us both equally; I request the same neglect, formally,
    in writing.                                          5/3/5/5
19. You turn me a quarter-turn weekly now, but only because the cat
    uses my sunny side as a bed - credit where due: the cat.
                                                         3/5/4/5
20. Below expectations: you named me Greg, introduced me to dates as
    'my plant son', then let Greg die while you were at a wedding.
                                                         4/3/4/4

Winner: merges 11's appraisal frame + hire twist with 9/14's petty
replacement grievance, and names watering, yellowing and the stolen
window (light) in one dense line; punchline lands in the back half.
Revision: 'since Lisbon' pins the yellowing to a specific absence,
and the closing list escalates window -> name -> water, so the
pettiest grievance (the replacement is named; I am not) lands just
before the plainest one (it also gets watered). That ordering is
the timing: corporate verdict first, small-minded envy last.
"""

import os
import sys

ENTRY = (
    "Rating: 2/5. Strength: buying plants. Development area: watering "
    "them. I'm your fourth 'low-maintenance' hire, yellowing since "
    "Lisbon while my replacement gets my window, a name, and water."
)


def validate_entry(text: str) -> str:
    """Enforce the sealed gate exactly: UTF-8, one line, 1-200 chars.

    The gate counts characters, not bytes, so a multibyte character
    (an em dash, a curly quote) costs one -- but it must still encode
    as UTF-8 and must not smuggle in a second line via a Unicode line
    separator (U+2028/U+2029) or a control character the judge would
    render as a break. Reject those outright rather than ship a line
    that reads as two.
    """
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not text:
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"length {len(text)} outside 1-200 characters")
    for ch in text:
        code = ord(ch)
        if ch in "\n\r\u2028\u2029":
            raise ValueError("entry must be exactly one line")
        if code < 0x20 or code == 0x7F:
            raise ValueError(f"control character U+{code:04X} not allowed")
    encoded = text.encode("utf-8")  # raises if not UTF-8 encodable
    if encoded.decode("utf-8") != text:
        raise ValueError("entry does not round-trip as UTF-8")
    return text


def main() -> int:
    text = validate_entry(ENTRY.strip())

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")

    print(text)
    print(f"{len(text)} characters, {len(text.encode('utf-8'))} bytes -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
