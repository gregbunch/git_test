#!/usr/bin/env python3
"""
Enneagram Personality Diagnostic Tool

This tool helps identify your Enneagram type through a series of questions.
The Enneagram is a personality typing system with 9 distinct types.
"""

import sys
from typing import Dict, List, Tuple


class EnneagramDiagnostic:
    """Main class for the Enneagram diagnostic tool."""

    def __init__(self):
        self.scores = {i: 0 for i in range(1, 10)}
        self.questions = self._initialize_questions()
        self.type_descriptions = self._initialize_descriptions()

    def _initialize_questions(self) -> List[Tuple[str, Dict[str, int]]]:
        """
        Initialize the diagnostic questions.
        Each question has answer choices that map to type scores.
        """
        return [
            (
                "When faced with a problem, I tend to:",
                {
                    "a) Focus on finding the right or perfect solution": 1,
                    "b) Think about how it affects others and how I can help": 2,
                    "c) Look for the most efficient way to succeed": 3,
                    "d) Explore my feelings and unique perspective on it": 4,
                    "e) Analyze it thoroughly and gather more information": 5,
                    "f) Consider potential risks and seek guidance": 6,
                    "g) Look for exciting possibilities and keep options open": 7,
                    "h) Take charge and confront it directly": 8,
                    "i) Try to maintain peace and see all perspectives": 9
                }
            ),
            (
                "My core motivation in life is to:",
                {
                    "a) Be good, ethical, and have integrity": 1,
                    "b) Be loved and needed by others": 2,
                    "c) Be successful and admired": 3,
                    "d) Be authentic and express my uniqueness": 4,
                    "e) Be knowledgeable and competent": 5,
                    "f) Be safe and secure": 6,
                    "g) Be happy and avoid pain": 7,
                    "h) Be strong and in control": 8,
                    "i) Have inner peace and harmony": 9
                }
            ),
            (
                "People would most likely describe me as:",
                {
                    "a) Principled, organized, and improvement-oriented": 1,
                    "b) Caring, generous, and people-pleasing": 2,
                    "c) Ambitious, adaptable, and image-conscious": 3,
                    "d) Creative, sensitive, and emotionally deep": 4,
                    "e) Analytical, private, and intellectually curious": 5,
                    "f) Loyal, responsible, and anxious": 6,
                    "g) Enthusiastic, spontaneous, and optimistic": 7,
                    "h) Confident, assertive, and protective": 8,
                    "i) Easygoing, supportive, and conflict-avoidant": 9
                }
            ),
            (
                "My biggest fear is:",
                {
                    "a) Being corrupt, defective, or wrong": 1,
                    "b) Being unloved or unwanted": 2,
                    "c) Being worthless or unsuccessful": 3,
                    "d) Having no identity or significance": 4,
                    "e) Being incompetent or overwhelmed": 5,
                    "f) Being without support or guidance": 6,
                    "g) Being deprived or trapped in pain": 7,
                    "h) Being controlled or vulnerable": 8,
                    "i) Loss of connection and conflict": 9
                }
            ),
            (
                "When stressed, I tend to:",
                {
                    "a) Become more critical and perfectionistic": 1,
                    "b) Become aggressive or demanding of attention": 2,
                    "c) Withdraw and become apathetic": 3,
                    "d) Become over-involved in tasks to feel useful": 4,
                    "e) Become hyperactive and scattered": 5,
                    "f) Become more anxious or reactive": 6,
                    "g) Become excessive and escapist": 7,
                    "h) Become more withdrawn and secretive": 8,
                    "i) Become stubborn and anxious": 9
                }
            ),
            (
                "My approach to relationships is:",
                {
                    "a) I want to improve and perfect them": 1,
                    "b) I focus on others' needs, sometimes neglecting my own": 2,
                    "c) I work to maintain a successful image": 3,
                    "d) I seek deep, meaningful connections": 4,
                    "e) I need space and may seem detached": 5,
                    "f) I value loyalty and trust above all": 6,
                    "g) I keep things fun and avoid heavy emotions": 7,
                    "h) I'm protective and honest, sometimes blunt": 8,
                    "i) I go with the flow to keep peace": 9
                }
            ),
            (
                "At work or in projects, I:",
                {
                    "a) Have high standards and attention to detail": 1,
                    "b) Focus on teamwork and supporting others": 2,
                    "c) Drive for results and recognition": 3,
                    "d) Bring creativity and a unique perspective": 4,
                    "e) Contribute expertise and strategic thinking": 5,
                    "f) Am reliable and consider potential problems": 6,
                    "g) Generate ideas and keep energy high": 7,
                    "h) Take charge and make tough decisions": 8,
                    "i) Mediate and create harmony": 9
                }
            ),
            (
                "My inner critic tells me:",
                {
                    "a) You must be perfect and do things right": 1,
                    "b) You must be needed and helpful to be worthy": 2,
                    "c) You must achieve and be successful": 3,
                    "d) You must be special and authentic": 4,
                    "e) You must be knowledgeable and prepared": 5,
                    "f) You must be careful and think ahead": 6,
                    "g) You must keep options open and stay positive": 7,
                    "h) You must be strong and not show weakness": 8,
                    "i) You must keep the peace and not rock the boat": 9
                }
            ),
            (
                "My greatest strength is:",
                {
                    "a) My integrity and commitment to doing what's right": 1,
                    "b) My empathy and ability to support others": 2,
                    "c) My drive and ability to accomplish goals": 3,
                    "d) My depth and authentic self-expression": 4,
                    "e) My wisdom and objective perspective": 5,
                    "f) My loyalty and ability to prepare for challenges": 6,
                    "g) My optimism and ability to see possibilities": 7,
                    "h) My strength and ability to protect others": 8,
                    "i) My acceptance and ability to see all sides": 9
                }
            ),
            (
                "When making decisions, I:",
                {
                    "a) Consider what is right and ethical": 1,
                    "b) Think about how it affects people I care about": 2,
                    "c) Evaluate what will lead to success": 3,
                    "d) Follow my feelings and intuition": 4,
                    "e) Analyze all available information": 5,
                    "f) Consider what could go wrong": 6,
                    "g) Choose what seems most interesting or fun": 7,
                    "h) Trust my gut and act decisively": 8,
                    "i) Try to find the path of least resistance": 9
                }
            ),
            (
                "My relationship with emotions is:",
                {
                    "a) I try to control them with reason and discipline": 1,
                    "b) I tune into others' emotions more than my own": 2,
                    "c) I set them aside to focus on tasks": 3,
                    "d) I feel them deeply and intensely": 4,
                    "e) I prefer to observe rather than feel": 5,
                    "f) I'm often anxious and uncertain about them": 6,
                    "g) I prefer positive emotions and avoid negative ones": 7,
                    "h) I express intensity and sometimes anger": 8,
                    "i) I minimize and merge with others' emotions": 9
                }
            ),
            (
                "What energizes me most is:",
                {
                    "a) Making things better and more orderly": 1,
                    "b) Helping others and being appreciated": 2,
                    "c) Achieving goals and being recognized": 3,
                    "d) Creating something meaningful and beautiful": 4,
                    "e) Learning and understanding complex ideas": 5,
                    "f) Being part of a trustworthy community": 6,
                    "g) New experiences and adventures": 7,
                    "h) Taking on challenges and asserting myself": 8,
                    "i) Comfortable routines and peaceful environments": 9
                }
            )
        ]

    def _initialize_descriptions(self) -> Dict[int, Dict[str, str]]:
        """Initialize detailed descriptions for each Enneagram type."""
        return {
            1: {
                "name": "The Reformer / Perfectionist",
                "core_trait": "Principled, purposeful, self-controlled, and perfectionistic",
                "description": """
Type 1s are motivated by a desire to be good, right, and to have integrity. They
are ethical, dedicated, and reliable. They strive for improvement and have a strong
inner critic. At their best, they are wise, discerning, and inspirational. Under
stress, they can become critical, controlling, and overly rigid.

Key characteristics:
- Strong sense of right and wrong
- High standards for themselves and others
- Detail-oriented and organized
- Fear of being corrupt or making mistakes
- Can be overly critical or rigid when stressed

Growth path: Learning to accept imperfection, being more flexible, and understanding
that "good enough" is often sufficient.
                """.strip()
            },
            2: {
                "name": "The Helper / Giver",
                "core_trait": "Caring, interpersonal, generous, and people-pleasing",
                "description": """
Type 2s are motivated by a need to be loved and needed. They are warm, caring, and
attentive to others' needs, often at the expense of their own. They build relationships
by being helpful and supportive. At their best, they are genuinely altruistic and
unconditionally loving. Under stress, they can become manipulative or resentful.

Key characteristics:
- Highly empathetic and nurturing
- Focus on relationships and connection
- Difficulty saying no or setting boundaries
- Fear of being unloved or unneeded
- Can become possessive or martyr-like when stressed

Growth path: Learning to acknowledge their own needs, setting healthy boundaries,
and understanding their inherent worth beyond what they do for others.
                """.strip()
            },
            3: {
                "name": "The Achiever / Performer",
                "core_trait": "Adaptable, success-oriented, driven, and image-conscious",
                "description": """
Type 3s are motivated by a need to be successful and admired. They are energetic,
optimistic, and excel at presenting themselves well. They are goal-oriented and
highly adaptable. At their best, they are authentic, inspiring, and generous. Under
stress, they can become overly competitive or deceptive about their image.

Key characteristics:
- Highly motivated and achievement-focused
- Adaptable and efficient
- Image-conscious and concerned with how others perceive them
- Fear of being worthless or unsuccessful
- Can become workaholic or lose touch with true self when stressed

Growth path: Learning to value authenticity over image, connecting with genuine
feelings, and finding worth beyond accomplishments.
                """.strip()
            },
            4: {
                "name": "The Individualist / Romantic",
                "core_trait": "Expressive, dramatic, self-absorbed, and temperamental",
                "description": """
Type 4s are motivated by a need to be authentic and unique. They are sensitive,
introspective, and often creative. They experience emotions deeply and seek meaning
and beauty. At their best, they are creative, inspiring, and emotionally honest.
Under stress, they can become self-absorbed, envious, or melancholic.

Key characteristics:
- Deep emotional awareness and sensitivity
- Creative and aesthetically oriented
- Sense of being different or missing something
- Fear of having no identity or significance
- Can become moody or self-pitying when stressed

Growth path: Learning to balance emotional intensity, finding beauty in ordinary
life, and developing equanimity and self-acceptance.
                """.strip()
            },
            5: {
                "name": "The Investigator / Observer",
                "core_trait": "Perceptive, innovative, secretive, and isolated",
                "description": """
Type 5s are motivated by a need to understand and be competent. They are analytical,
insightful, and intellectually curious. They conserve energy and prefer observation
to participation. At their best, they are visionary pioneers and innovative thinkers.
Under stress, they can become detached, isolated, or eccentric.

Key characteristics:
- Highly analytical and cerebral
- Need for privacy and personal space
- Minimize needs and conserve resources
- Fear of being incompetent or overwhelmed
- Can become isolated or lost in thoughts when stressed

Growth path: Learning to engage with the world, connect with feelings, and trust
that they have enough resources to participate fully in life.
                """.strip()
            },
            6: {
                "name": "The Loyalist / Skeptic",
                "core_trait": "Engaging, responsible, anxious, and suspicious",
                "description": """
Type 6s are motivated by a need for security and support. They are reliable,
hard-working, and committed. They anticipate problems and prepare for worst-case
scenarios. At their best, they are courageous, loyal, and supportive. Under stress,
they can become anxious, defensive, or overly dependent on authority.

Key characteristics:
- Strong sense of loyalty and responsibility
- Vigilant and prepared for potential problems
- Can be both trusting and skeptical
- Fear of being without support or guidance
- Can become anxious or reactive when stressed

Growth path: Learning to trust themselves and others, manage anxiety, and have
faith in their own abilities and the goodness of life.
                """.strip()
            },
            7: {
                "name": "The Enthusiast / Epicure",
                "core_trait": "Spontaneous, versatile, acquisitive, and scattered",
                "description": """
Type 7s are motivated by a need to be happy and avoid pain. They are enthusiastic,
optimistic, and love new experiences. They are future-oriented and seek stimulation.
At their best, they are joyful, grateful, and appreciative. Under stress, they can
become scattered, escapist, or self-centered.

Key characteristics:
- Optimistic and adventurous
- Quick-thinking and versatile
- Avoid negative emotions and experiences
- Fear of being deprived or trapped in pain
- Can become scattered or excessively escapist when stressed

Growth path: Learning to stay present with difficult emotions, follow through on
commitments, and find depth and satisfaction in what they already have.
                """.strip()
            },
            8: {
                "name": "The Challenger / Protector",
                "core_trait": "Self-confident, decisive, willful, and confrontational",
                "description": """
Type 8s are motivated by a need to be strong and in control. They are assertive,
protective, and value honesty. They take charge naturally and stand up for themselves
and others. At their best, they are heroic, magnanimous, and inspiring. Under stress,
they can become dominating, intimidating, or insensitive.

Key characteristics:
- Strong, confident, and assertive
- Direct and honest in communication
- Protective of the vulnerable
- Fear of being controlled or showing vulnerability
- Can become confrontational or domineering when stressed

Growth path: Learning to show vulnerability, moderate intensity, and trust others
to handle responsibilities.
                """.strip()
            },
            9: {
                "name": "The Peacemaker / Mediator",
                "core_trait": "Receptive, reassuring, complacent, and resigned",
                "description": """
Type 9s are motivated by a need for peace and harmony. They are accepting, trusting,
and stable. They see multiple perspectives and mediate conflicts well. At their best,
they are indomitable, inclusive, and healing. Under stress, they can become passive,
stubborn, or neglectful of their own needs.

Key characteristics:
- Peaceful and harmonious
- See all sides of an issue
- Tend to merge with others' agendas
- Fear of conflict and disconnection
- Can become passive-aggressive or stubborn when stressed

Growth path: Learning to assert themselves, develop their own opinions, and
understand that conflict can lead to deeper connection.
                """.strip()
            }
        }

    def display_welcome(self):
        """Display welcome message and instructions."""
        print("\n" + "="*70)
        print("ENNEAGRAM PERSONALITY DIAGNOSTIC")
        print("="*70)
        print("\nWelcome to the Enneagram Diagnostic Tool!")
        print("\nThe Enneagram is a personality typing system that identifies")
        print("nine distinct personality types, each with unique motivations,")
        print("fears, and behavioral patterns.")
        print("\nThis diagnostic will ask you a series of questions to help")
        print("identify your dominant Enneagram type.")
        print("\nPlease answer honestly based on your natural tendencies,")
        print("not how you wish to be or think you should be.")
        print("="*70 + "\n")

    def ask_questions(self):
        """Present questions to the user and collect responses."""
        print("Please answer the following questions by entering the letter")
        print("of your choice (a-i).\n")

        for i, (question, answers) in enumerate(self.questions, 1):
            print(f"\nQuestion {i} of {len(self.questions)}:")
            print(f"{question}\n")

            # Display all answer options
            for answer_text in sorted(answers.keys()):
                print(f"  {answer_text}")

            # Get user response
            while True:
                response = input("\nYour answer: ").strip().lower()

                # Find the answer that starts with the user's response
                found = False
                for answer_key, type_num in answers.items():
                    if answer_key.lower().startswith(response + ")"):
                        self.scores[type_num] += 1
                        found = True
                        break

                if found:
                    break
                else:
                    print("Invalid choice. Please enter a letter from a-i.")

    def calculate_results(self) -> List[Tuple[int, int]]:
        """Calculate and return sorted results."""
        # Sort types by score (descending)
        sorted_scores = sorted(self.scores.items(), key=lambda x: x[1], reverse=True)
        return sorted_scores

    def display_results(self, sorted_scores: List[Tuple[int, int]]):
        """Display the diagnostic results."""
        print("\n" + "="*70)
        print("YOUR RESULTS")
        print("="*70 + "\n")

        # Display score breakdown
        print("Score breakdown:")
        print("-" * 40)
        for type_num, score in sorted_scores:
            type_info = self.type_descriptions[type_num]
            bar = "█" * score
            print(f"Type {type_num}: {bar} ({score} points)")

        # Primary type
        primary_type = sorted_scores[0][0]
        primary_score = sorted_scores[0][1]

        print("\n" + "="*70)
        print(f"YOUR PRIMARY TYPE: Type {primary_type}")
        print("="*70 + "\n")

        type_info = self.type_descriptions[primary_type]
        print(f"{type_info['name']}")
        print(f"\nCore Trait: {type_info['core_trait']}")
        print(f"\n{type_info['description']}")

        # Check for wing or close secondary type
        if len(sorted_scores) > 1:
            secondary_type = sorted_scores[1][0]
            secondary_score = sorted_scores[1][1]

            if secondary_score >= primary_score * 0.7:  # If within 30% of primary
                print("\n" + "-"*70)
                print(f"STRONG SECONDARY TYPE: Type {secondary_type}")
                print("-"*70 + "\n")

                secondary_info = self.type_descriptions[secondary_type]
                print(f"{secondary_info['name']}")
                print(f"\nYou show significant traits of this type as well.")
                print("This could be a wing type or indicate balanced development.")

        print("\n" + "="*70)
        print("NEXT STEPS")
        print("="*70 + "\n")
        print("This diagnostic provides a starting point for understanding your")
        print("Enneagram type. For deeper insight:")
        print("  • Read about your type in depth")
        print("  • Explore wing types (adjacent numbers)")
        print("  • Learn about stress and growth arrows")
        print("  • Consider working with an Enneagram coach")
        print("  • Reflect on whether the description resonates with you")
        print("\n" + "="*70 + "\n")

    def run(self):
        """Run the complete diagnostic."""
        try:
            self.display_welcome()

            # Ask if user wants to continue
            start = input("Press Enter to begin (or 'q' to quit): ").strip().lower()
            if start == 'q':
                print("Diagnostic cancelled.")
                return

            self.ask_questions()
            results = self.calculate_results()
            self.display_results(results)

        except KeyboardInterrupt:
            print("\n\nDiagnostic interrupted by user.")
            sys.exit(0)
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            sys.exit(1)


def main():
    """Main entry point for the program."""
    diagnostic = EnneagramDiagnostic()
    diagnostic.run()


if __name__ == "__main__":
    main()
