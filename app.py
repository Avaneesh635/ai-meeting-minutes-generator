import streamlit as st

from meeting_analyzer import analyze_meeting

st.set_page_config(
    page_title="AI Meeting Minutes Generator",
    page_icon="📝",
    layout="wide"
)

st.title("📝 AI Meeting Minutes Generator")

st.write(
    "Generate professional meeting minutes, action items, deadlines and follow-up emails."
)

transcript = st.text_area(
    "Paste Meeting Transcript",
    height=300
)

if st.button("Generate Meeting Minutes"):

    if transcript:

        with st.spinner("Generating Meeting Minutes..."):

            result = analyze_meeting(transcript)

        st.divider()

        st.header("📌 Meeting Minutes")

        st.subheader("Meeting Title")

        st.info(
            result.get(
                "meeting_title",
                ""
            )
        )

        st.subheader("📄 Meeting Summary")

        st.write(
            result.get(
                "meeting_summary",
                ""
            )
        )

        st.subheader("👥 Attendees")

        attendees = result.get(
            "attendees",
            []
        )

        if attendees:

            for attendee in attendees:

                st.success(attendee)

        else:

            st.info("No attendees identified.")

        st.subheader("🎯 Key Decisions")

        decisions = result.get(
            "key_decisions",
            []
        )

        if decisions:

            for decision in decisions:

                st.success(decision)

        else:

            st.info("No key decisions found.")

        st.subheader("✅ Action Items")

        actions = result.get(
            "action_items",
            []
        )

        if actions:

            for action in actions:

                st.success(action)

        else:

            st.info("No action items found.")

        st.subheader("📅 Deadlines")

        deadlines = result.get(
            "deadlines",
            []
        )

        if deadlines:

            for deadline in deadlines:

                st.warning(deadline)

        else:

            st.info("No deadlines identified.")

        st.subheader("⚠️ Risks")

        risks = result.get(
            "risks",
            []
        )

        if risks:

            for risk in risks:

                st.error(risk)

        else:

            st.info("No risks identified.")

        st.subheader("➡️ Next Steps")

        next_steps = result.get(
            "next_steps",
            []
        )

        if next_steps:

            for step in next_steps:

                st.success(step)

        else:

            st.info("No next steps identified.")

        st.subheader("✉️ Follow-up Email")

        email = result.get(
            "follow_up_email",
            ""
        )

        st.write(email)

        report = f"""
MEETING TITLE

{result.get('meeting_title','')}

MEETING SUMMARY

{result.get('meeting_summary','')}

ATTENDEES

{chr(10).join(attendees)}

KEY DECISIONS

{chr(10).join(decisions)}

ACTION ITEMS

{chr(10).join(actions)}

DEADLINES

{chr(10).join(deadlines)}

RISKS

{chr(10).join(risks)}

NEXT STEPS

{chr(10).join(next_steps)}

FOLLOW-UP EMAIL

{email}
"""

        st.download_button(
            label="📥 Download Meeting Minutes",
            data=report,
            file_name="meeting_minutes.txt",
            mime="text/plain"
        )

    else:

        st.warning(
            "Please paste a meeting transcript."
        )