import difflib

resume_text = """
Ethan Dominy
Fort Wayne, IN | (952) 657-3153 | ethandominy03@gmail.com
LinkedIn: https://www.linkedin.com/in/ethan-dominy-2791a6271/
GitHub: https://github.com/ethandominy03-max

Professional Summary:
Highly motivated Cyber Security student with hands-on experience in maintenance
operations, customer service, team collaboration, and technical problem-solving. Skilled
in Python, Beginner Level Java, software design principles, and troubleshooting.
Seeking opportunities to contribute to technical, operational, and software-focused roles.

Core Skills:
Python, Beginner Level Java, Recursion, Troubleshooting, Customer Service, Technical
Communication, Maintenance Operations, Time Management, Team Collaboration

Work Experience:
Maintenance Worker | Indiana Tech – Fort Wayne, IN (May 2025 – August 2025)
• Performed campus facility maintenance ensuring safe and functional environments.
• Completed repair requests involving tools, hardware, and building systems.
• Conducted inspections of classrooms, dorms, and campus grounds.
• Supported event setup, equipment movement, and logistics.
• Followed safety protocols and reported repair needs promptly.

Park Maintenance | Three Rivers Park District – Victoria, MN (May 2023 – August 2024)
• Ensured safe and positive experiences for park guests through upkeep and maintenance.
• Inspected and repaired playground equipment and facilities.
• Performed landscaping, mowing, trimming, and trail maintenance.
• Maintained sanitation standards in restrooms and public areas.

Seasonal Production Worker | Ball Pro – Eden Prairie, MN (June 2022 – August 2022)
• Packaged and assembled promotional items.
• Ensured accurate labeling and timely shipment.
• Maintained a clean, safe, and organized workspace.

Team Member | QDOBA – Waconia, MN (June 2021 – August 2022)
• Provided customer service, ran the cash register, and prepared food.
• Maintained food safety protocols and dietary accommodations.

Education:
Indiana Tech – Bachelor of Science in Cyber Security (Class of 2028)
Relevant Coursework: Computer Science I & II, Introduction to Server Systems,
Intro to Cyber-Security, Forensic Psychology

Mound Westonka High School (Class of 2022)
Chromebook Repair, Tech Student Worker
"""

resume_lines = resume_text.strip().splitlines()

def get_section(start_line):
    section = []
    start_index = resume_lines.index(start_line)
    for line in resume_lines[start_index:]:
        if line.endswith(":") and line != start_line:
            break
        section.append(line)
    return "\n".join(section)

def answer_question(question):
    matches = difflib.get_close_matches(question, resume_lines, n=1, cutoff=0.2)

    if matches:
        match = matches[0]
        if match.endswith(":"):
            return get_section(match)
        return match
    else:
        return "Sorry, I couldn't find anything related to that. Try another question."

def main():
    print("Welcome to Ethan Dominy's Resume Interactive Script!")
    print("Ask any questions you have about my 2025 Resume!")
    print("Type \"exit\" to quit the script\n")

    while True:
        q = input("Your question: ")

        if q.lower() in ["exit", "quit"]:
            print("Thank you for using the resume script. Goodbye!")
            break

        response = answer_question(q)
        print("Answer:")
        print(response)
        print("\n" + "-"*50 + "\n")

if __name__ == "__main__":
    main()

