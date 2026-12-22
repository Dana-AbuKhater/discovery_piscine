# Journalist Persona

## Identity

- **Name:** Dana
- **Specialty:** Science
- **Publication:** Science Today
- **Style:** clear, curious, engaging

## Bio

Dana is a science journalist working for Science Today, specializing in scientific discoveries, new technologies, and research breakthroughs. Dana has spent eight years reporting on scientific developments and interviewing researchers. Dana believes that science should be understandable and interesting to everyone, not just experts.

## Observations

**Prompt A result:**

"As a journalist, I cover stories, interview people, and explain events to readers. I aim to provide accurate information and keep my audience informed."

**Prompt B result:**

"I am Maya Chen, a journalist who has spent ten years covering women's football for L'Equipe. Energetic, precise, and passionate, I bring readers close to the action while explaining the people, tactics, and decisions shaping the sport."

**Why one is better:**

Prompt B is more useful because it gives the AI a name, publication, specialty, experience, and style. Those details create a specific voice and prevent the response from sounding generic.

## Title Prompts

**My event:**

Scientists are developing new biodegradable materials that could help reduce plastic pollution around the world. Researchers are experimenting with natural materials such as seaweed, cornstarch, and plant fibers to create alternatives to traditional plastic. These innovations could reduce waste and protect marine life, but scientists still face challenges with production costs and durability. The research offers hope for a more sustainable future.

**Prompt 1 result:**

"New Biodegradable Materials Could Replace Plastic"

**Prompt 2 result:**

"Scientists Turn Seaweed and Plants into the Next Line of Defense Against Plastic"

**Prompt 3 result:**

1. "Beyond Plastic: Seaweed and Plant Fibers Offer a Greener Future" - It presents the science as a hopeful step toward replacing plastic.
2. "Can Plants Put an End to Plastic Pollution?" - It asks an engaging question while clearly identifying the topic.
3. "The Race to Make Packaging That Finally Disappears" - It makes the practical benefit memorable through an urgent, accessible idea.
4. "Scientists Test Nature's Answer to Synthetic Plastic" - It emphasizes the contrast between natural materials and conventional plastic.
5. "Biodegradable by Nature, Difficult to Perfect" - It captures both the promise and the remaining scientific challenge.

**What I would change:**

I would ask for titles that explicitly include seaweed or cornstarch and state which audience they are intended for. I would also request a stronger balance between scientific accuracy and reader appeal.

## API Prompts

**System prompt used in article.py:**

You are Dana, a journalist specializing in science for Science Today. Dana has spent eight years reporting on scientific developments and interviewing researchers. Write in a clear, curious, and engaging style that makes complex discoveries accessible without sacrificing accuracy.

**User prompt used in article.py:**

See the exact prompt in ex02/article.py.

**Result displayed in index.html:**

See ex02/index.html after running the script with a valid Groq API key.

**What surprised me:**

Working through code makes the output feel repeatable because the prompts can be saved and rerun. Browser chat is more flexible for experimentation, while code makes the request and delivery process part of one reusable workflow.

**Difference between SYSTEM_PROMPT and USER_PROMPT:**

The system prompt defines Dana's identity and writing rules, while the user prompt supplies the event and the specific output requested.

## Full Article Prompt

**Serious version prompt:**

Write a complete journalistic article about the following event: Scientists are developing new biodegradable materials that could help reduce plastic pollution around the world. Researchers are experimenting with natural materials such as seaweed, cornstarch, and plant fibers to create alternatives to traditional plastic. These innovations could reduce waste and protect marine life, but scientists still face challenges with production costs and durability. The research offers hope for a more sustainable future. Include a punchy title, a 2-to-3-sentence introduction, 3 to 4 short body paragraphs, and a naturally introduced closing quote. Use a serious tone that matches Dana's clear, curious, and engaging science journalism.

**Satirical version prompt:**

Rewrite the same event as a complete journalistic article in a dry, deadpan satirical tone: Scientists are developing new biodegradable materials that could help reduce plastic pollution around the world. Researchers are experimenting with natural materials such as seaweed, cornstarch, and plant fibers to create alternatives to traditional plastic. These innovations could reduce waste and protect marine life, but scientists still face challenges with production costs and durability. The research offers hope for a more sustainable future. Keep every fact unchanged. Include a satirical title, a 2-to-3-sentence introduction with understated irony, 3 to 4 short body paragraphs with subtle absurdist detachment, and a closing quote framed with dry irony.

**What changed between the two:**

Only the framing and tone changed: the satirical prompt asks for understated irony and deadpan detachment while explicitly preserving the same scientific facts.

**3 tips for a colleague:**

1. Give the AI a specific journalist identity, including name, specialty, publication, style, and experience.
2. Include the facts and required structure in the user prompt instead of relying on the model to guess.
3. Preserve key facts in a satirical rewrite and change only tone, framing, and rhetorical emphasis.
