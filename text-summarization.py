# Import pipeline from transformers library
try:
    # Show error if transformers is not installed
    from transformers import pipeline # pyright: ignore[reportMissingImports]
except ImportError:
    raise ImportError("Please install transformers: pip install transformers torch")
# Function to summarize long text
def summarize_text(text,max_length=50):
    # Function to summarize long text
    summarizer = pipeline('summarization', model='t5-small')
    # Generate summary
    summary = summarizer(text, max_length=max_length, min_length= 20, do_sample=False)
    # Return summarized text
    return summary[0]['summary_text']
# Main program starts here
if __name__ == '__main__':
    long_text = """
        Artificial Intelligence (AI) refers to the development of computer systems that can
perform tasks typically requiring human intelligence. These tasks include problem
solving, decision-making, language understanding, and visual perception. AI systems are
designed to simulate human cognitive abilities using algorithms, data, and
computational power.
The concept of AI dates back to the 1950s when researchers began exploring how
machines could mimic human thought processes. Over time, advancements in
computing power, data availability, and algorithmic improvements have propelled AI
into real-world applications.
AI is categorized into three types based on its capabilities:
Narrow AI (Weak AI): Focused on performing a specific task, such as virtual assistants
(e.g., Siri, Alexa) or recommendation systems.
General AI (Strong AI): Capable of understanding, learning, and performing any
intellectual task that a human can do. This level of AI remains theoretical.
Super AI: A hypothetical form of AI that surpasses human intelligence in all aspects.
AI integrates various technologies like machine learning (ML), natural language
processing (NLP), computer vision, and robotics. Machine learning, a subset of AI,
enables systems to improve automatically through experience by analyzing data
patterns.
  Today, AI is widely applied across industries:
Healthcare: AI assists in medical diagnosis, drug discovery, and personalized
treatment.
Finance: Fraud detection, automated trading, and risk assessment leverage AI
models.
Retail: Personalized recommendations and inventory management enhance
customer experience.
Automotive: Self-driving vehicles rely heavily on AI for navigation and decision
making.
While AI presents significant benefits, it also raises ethical concerns regarding data
privacy, job displacement, and algorithmic bias. Responsible AI development requires
transparency, accountability, and fairness to ensure its positive impact on society.
In conclusion, AI continues to evolve, offering innovative solutions across industries,
making it a transformative force in the modern world.
    """
    # Call summarization function
    summary_result = summarize_text(long_text)

    # Print final summary output
    print('Summary \n ', summary_result)