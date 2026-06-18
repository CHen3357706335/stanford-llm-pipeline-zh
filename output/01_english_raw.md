# 斯坦福 CS324 大语言模型课程 — 第一讲 英文原始转写
> 音频文件：`斯坦福llm01.m4a`
> 转写模型：OpenAI Whisper

---
**[00:00:00 → 00:00:13]**

Hello, everyone, and welcome to CME 295, Transformers and Large Language Models.

**[00:00:13 → 00:00:20]**

My name is Afshin, and I will be teaching this class with Shervin, who's in the back.

**[00:00:20 → 00:00:23]**

Before I start, I'm just going to introduce ourselves.

**[00:00:24 → 00:00:31]**

So we're twin brothers, and we actually had kind of a similar background.

**[00:00:31 → 00:00:37]**

So we both went to a school in France called Central Paris, and then we each went our way.

**[00:00:37 → 00:00:43]**

So on my end, I went to MIT, and then Shervin went to Stanford to do the ICME master's program.

**[00:00:45 → 00:00:51]**

And after that, I guess our industry background is very similar as well.

**[00:00:51 → 00:00:55]**

So I first went to Uber, and then Shervin came to Uber as well.

**[00:00:55 → 00:00:57]**

And then Shervin left to Google, and I went to Google.

**[00:00:58 → 00:01:02]**

And then very recently, I joined Netflix, and Shervin joined Netflix as well.

**[00:01:02 → 00:01:05]**

And we've been working on large language models.

**[00:01:07 → 00:01:12]**

So yeah, I guess we have technical backgrounds and mostly oriented towards LLMs.

**[00:01:14 → 00:01:16]**

Okay, so why are we doing this class?

**[00:01:16 → 00:01:21]**

So since 2020, Shervin and I have been specializing in NLP,

**[00:01:21 → 00:01:28]**

and we've been giving this class in a format of a workshop that was done on a yearly basis.

**[00:01:29 → 00:01:35]**

So in 2021, 2022, 2023, 2024, ChadGPD came in 2022,

**[00:01:35 → 00:01:39]**

and suddenly there was a lot of interest for LLMs.

**[00:01:40 → 00:01:46]**

And so it's actually last spring that we started to offer this class

**[00:01:46 → 00:01:50]**

as a Stanford course that is now called CME 295.

**[00:01:51 → 00:01:52]**

And this is the second instance.

**[00:01:56 → 00:01:59]**

So what can you expect from this class?

**[00:02:00 → 00:02:04]**

So first of all, LLMs are basically everywhere now.

**[00:02:05 → 00:02:08]**

And I guess our goal here is twofold.

**[00:02:08 → 00:02:15]**

So the first one is to learn about the underlying mechanism that makes all this work.

**[00:02:15 → 00:02:17]**

And we're going to see the transformer,

**[00:02:17 → 00:02:22]**

which is the foundational architecture that makes all this work.

**[00:02:22 → 00:02:29]**

And then the second thing is to know how these LLMs are trained and where they are applied.

**[00:02:31 → 00:02:35]**

So in case you're still wondering if this class is good for you,

**[00:02:36 → 00:02:42]**

I would say that this class is great for people who just in general have an interest in this field,

**[00:02:43 → 00:02:47]**

either because you wanted to make it your career goal,

**[00:02:47 → 00:02:50]**

if you want to be a research scientist or an ML scientist,

**[00:02:51 → 00:02:58]**

or if you want to develop like a personal project that relies on LLMs to some extent,

**[00:02:58 → 00:03:01]**

to just like knowing the caveats against what works, what doesn't.

**[00:03:02 → 00:03:07]**

Or just say if you're in a separate field and you just want to know how this whole AI,

**[00:03:07 → 00:03:11]**

GenAI, LLMs thing works, and how you can apply it to your domain.

**[00:03:13 → 00:03:19]**

Okay, so now in terms of prerequisites, I would say that at a very minimum,

**[00:03:20 → 00:03:27]**

you should have some foundations in ML, like basically know how a model is trained,

**[00:03:27 → 00:03:34]**

how a model is trained, what a neural network is, and also some basics in linear algebra,

**[00:03:34 → 00:03:38]**

so basically how matrices are multiplied, for instance.

**[00:03:39 → 00:03:46]**

But even if you have kind of a developing, I guess, competency in these fields, I guess it's fine.

**[00:03:46 → 00:03:51]**

We'll still be here to help you out. I guess this is like the ideal set of prerequisites.

**[00:03:51 → 00:04:00]**

Cool, so still on the logistics, so this class will be held every Friday from 3.30 to 5.20,

**[00:04:01 → 00:04:03]**

and it will be held here.

**[00:04:06 → 00:04:13]**

So this class is two units, and you have the choice to either take it as a letter or a credit,

**[00:04:14 → 00:04:22]**

non-credit. So as you could tell from the setup, we're basically recording this class,

**[00:04:23 → 00:04:29]**

and if you cannot for some reason attend this time, the slots, we'll make sure we're serving to

**[00:04:30 → 00:04:36]**

make the recordings available either tonight, like every Friday night, or on Saturday.

**[00:04:36 → 00:04:46]**

Okay, so in terms of the grades, so what we're doing for this quarter is to have two exams.

**[00:04:47 → 00:04:55]**

So one is the midterm, which will be happening during our fifth instance, which is October 24th,

**[00:04:56 → 00:05:00]**

and then the second exam will be the final exam, which will be held

**[00:05:01 → 00:05:09]**

like in the week of December 8th, so the date is still TBD, so we'll let you know.

**[00:05:13 → 00:05:20]**

So every time we have a lecture, we'll be posting the slides and the recordings on the website,

**[00:05:21 → 00:05:24]**

and in case you're interested, we also have the syllabus in there,

**[00:05:24 → 00:05:28]**

so you can know a little bit what are the topics that we'll be talking about.

**[00:05:28 → 00:05:34]**

And the class textbook is the Super Study Guide, Transformer, and LLM's,

**[00:05:35 → 00:05:40]**

so we have a copy here in case you want to take a look. So yeah, I guess a lot of the concepts that

**[00:05:40 → 00:05:46]**

we have in this class will actually be in the book, so I guess it's a helpful way to follow this as

**[00:05:46 → 00:05:55]**

well. And also we did some kind of very short condensed version of this whole class that we

**[00:05:55 → 00:06:00]**

called the VIP Cheat Sheet, so this one is available on GitHub in case you're interested.

**[00:06:01 → 00:06:07]**

And yeah, we also translated it into a number of languages now. By the way, if your language is

**[00:06:07 → 00:06:11]**

not there, let us know, and yeah, happy to work on that as well together.

**[00:06:14 → 00:06:19]**

Okay, cool. I think it's the last things on the logistics part, so in terms of announcements,

**[00:06:19 → 00:06:24]**

we'll be posting things on Canvas. In case you have any questions, you can leave a comment

**[00:06:24 → 00:06:29]**

if you have any questions. You can, of course, reach out to us, but there is also a tab on

**[00:06:29 → 00:06:35]**

Canvas that's called Ed's. I'm sure you're familiar, so yeah, just click on that, just

**[00:06:35 → 00:06:44]**

post your question, and then Shervin and I will be responding. And yeah, I guess to reach out to us,

**[00:06:44 → 00:06:48]**

you have this mailing list or just like, you know, we're just two, so just ping us.

**[00:06:48 → 00:06:54]**

Cool, so on the logistics, do we have any questions so far? And one thing I forgot to mention

**[00:06:54 → 00:07:02]**

is that given that we're recording this class, I guess if you're asking a question, it may not be

**[00:07:02 → 00:07:07]**

super clear for the viewer what your question was, so I'm going to make an effort to just repeat your

**[00:07:07 → 00:07:15]**

question. It will sound weird, but yeah, I'll try to not forget. But yeah, so yeah, any questions so

**[00:07:15 → 00:07:19]**

far on the logistics? Yep.

**[00:07:26 → 00:07:31]**

So the question is whether they're like coding parts in the exams, so the answer is no. So the

**[00:07:31 → 00:07:37]**

exams will purely focus on concepts that we see in class, and actually it's not meant to, you know,

**[00:07:37 → 00:07:43]**

trap you. So I guess if you follow the class, if you see the slides and like, you know,

**[00:07:43 → 00:07:49]**

you see the slides and like the concepts that we see should be fine. Yeah.

**[00:07:53 → 00:07:59]**

Oh yeah, the question is if you're waitlisted, what do you do? I think, so by experience, you know,

**[00:07:59 → 00:08:04]**

a lot of people will kind of finalize their schedule. Some people will drop, some won't.

**[00:08:04 → 00:08:08]**

In case you're still waitlisted, you know, come talk to us, but I'm pretty confident,

**[00:08:08 → 00:08:11]**

you know, it's going to be okay because I think the waitlist right now is like six.

**[00:08:12 → 00:08:16]**

So yeah, I think it should be fine. Cool. Yeah.

**[00:08:19 → 00:08:26]**

They will be on the websites, and we'll make sure to also post a link on canvas. Yeah. So the

**[00:08:26 → 00:08:31]**

question was where are the slides? And they're on the websites. Cool. Yeah.

**[00:08:31 → 00:08:44]**

So the question is on the weighting of the exams. So yeah, there is no homework.

**[00:08:45 → 00:08:51]**

So 50% is midterm, 50% is final. And no, no grades. I mean, no weights apart from that.

**[00:08:52 → 00:08:57]**

And in particular, I mean, if this slide is conflicting with something, just keep in mind

**[00:08:57 → 00:09:03]**

that we are recording this. So it's fine if you, if you can at the time. Yeah.

**[00:09:06 → 00:09:15]**

Sorry. Oh, is the question that the final is about just the second half of the class?

**[00:09:16 → 00:09:21]**

We've not, we have not written the exam yet, but I think this is something we're thinking of. So

**[00:09:21 → 00:09:25]**

yeah, the final is probably going to be the second half, about the second half of the topics.

**[00:09:27 → 00:09:37]**

Cool. Okay. Long story short, 50% midterm, 50% exam, final exam. And yeah, it's a fun class.

**[00:09:39 → 00:09:45]**

Cool. So with that, I'm going to just slowly start the class. So another thing that I want

**[00:09:45 → 00:09:50]**

to mention was every time we're talking about something, you will see that at the bottom of

**[00:09:50 → 00:09:56]**

the slide, there will be a source. It's mostly for, so first to credit whatever we're recording,

**[00:09:56 → 00:10:03]**

but also for you to kind of dig into those material a little bit more in case you're

**[00:10:03 → 00:10:08]**

interested. Because of course we have only like two hours per week and we only have

**[00:10:08 → 00:10:14]**

nine or 10 weeks. So there's nowhere near the, you know, enough time for us to cover everything.

**[00:10:16 → 00:10:23]**

And the second disclaimer is you will see that the fields is full of abbreviations. So I myself

**[00:10:23 → 00:10:29]**

was completely scared of them when I started. But hopefully by the end of the class,

**[00:10:29 → 00:10:35]**

you will have a mental mapping of what these abbreviations mean, respect to what they correspond

**[00:10:35 → 00:10:40]**

to. So yeah, so if you have that mental mapping towards the end of the class, then we know we

**[00:10:40 → 00:10:49]**

did a good job. So with that, let's start. And I guess we will start at the very high level,

**[00:10:49 → 00:10:58]**

because I would just assume that we're starting from scratch. And we're going to talk about NLP

**[00:10:58 → 00:11:06]**

in general. So NLP is going to be our first abbreviation. So NLP stands for Natural Language

**[00:11:06 → 00:11:13]**

Processing. And it is a field that is around like manipulating text, just computing things with text.

**[00:11:14 → 00:11:20]**

And at a very high level, you can basically classify NLP tasks into three buckets.

**[00:11:21 → 00:11:28]**

So the first bucket is what we call classification. So we have an input text as an input.

**[00:11:29 → 00:11:36]**

And then what we want is to predict something. So one example is you have a movie review,

**[00:11:37 → 00:11:42]**

and you want to predict whether the sentiment is positive, negative, or neutral.

**[00:11:42 → 00:11:49]**

So that's one example. You can also have intent detection, just knowing what, for instance,

**[00:11:49 → 00:11:54]**

the person wants to do. So let's suppose you say, I want to create an alarm for tomorrow.

**[00:11:54 → 00:12:01]**

So the intent here is create an alarm. So also to detect the language. So for instance, if you write

**[00:12:01 → 00:12:09]**

in French, you want to detect that text is in French. Topic modeling. The second category is

**[00:12:09 → 00:12:16]**

the second category is what we call multi classification. So we still have a text that's

**[00:12:16 → 00:12:23]**

input. But this time, we predict more than one thing. So you have a number of tasks

**[00:12:23 → 00:12:31]**

in that bucket as well. So one that is very popular is called named entity recognition, aka

**[00:12:31 → 00:12:40]**

NER. So what that task does is given an input text, we want to basically label some specific words,

**[00:12:40 → 00:12:47]**

like for instance, identifying whether something is a location or a time, and so on.

**[00:12:49 → 00:12:53]**

And then you have some other tasks as well that are a little bit more on the linguistic side.

**[00:12:53 → 00:12:58]**

I think they're less trendy now, but I guess 10 years ago, it was something that people

**[00:12:58 → 00:13:04]**

would study a lot. So part of speech tagging, which is about just figuring out which word is

**[00:13:04 → 00:13:11]**

a noun, a verb, etc. Or some parsing related tasks or dependency or constituency parsing.

**[00:13:13 → 00:13:20]**

And then the last bucket, which is very popular these days, is the generation bucket.

**[00:13:20 → 00:13:30]**

So you have the text as input, and you also have text as output. And here the length can be variable,

**[00:13:30 → 00:13:36]**

meaning you don't know what the length of your output text will be beforehand. So here you have

**[00:13:36 → 00:13:41]**

several tasks. So for instance, you have machine translation. So for instance, something in English,

**[00:13:41 → 00:13:47]**

and I wanted to let's say German. Question answering. So typically, you know, the chat

**[00:13:47 → 00:13:52]**

GPT Gemini that you're using, you know, the assistant. So you ask a question and you have

**[00:13:52 → 00:13:59]**

a response. And then you have like other tasks as well, like summarization, you want to summarize

**[00:13:59 → 00:14:06]**

an article, let's say, or just generate something. So something can be generate codes, generate a poem,

**[00:14:06 → 00:14:08]**

can also be a lot of things.

**[00:14:08 → 00:14:17]**

Cool. So now what we do is go through these tasks one by one to just illustrate what people

**[00:14:17 → 00:14:24]**

typically handle with. So we're going to start with the first bucket, which is the classification

**[00:14:24 → 00:14:29]**

bucket. And here we're going to illustrate this with the sentiment extraction task.

**[00:14:30 → 00:14:36]**

So let's suppose we have a sentence, this teddy bear is so cute. We want to make it look like

**[00:14:36 → 00:14:41]**

cute. We want our model to predict, you know, this to be a positive sentiment.

**[00:14:43 → 00:14:47]**

Typically, what you would use is, you know, data sets that are around, you know, sentiment

**[00:14:47 → 00:14:53]**

extraction data sets. So I mentioned movie reviews. So this is IMDB critics, but you also have

**[00:14:53 → 00:15:01]**

reviews about products, Amazon reviews, or, you know, tweets. Now, I guess it's called X. So X

**[00:15:01 → 00:15:10]**

posts. And the way you would evaluate such outputs would be by typically using traditional

**[00:15:10 → 00:15:17]**

classification metrics. So you have accuracy, which is, you know, how many, what is the percentage

**[00:15:17 → 00:15:24]**

of the observations that you correctly predicted. But you also have two key metrics, which I'm just

**[00:15:24 → 00:15:30]**

going to remind, I'm not sure if everyone knows about them. So one is precision, which is out of

**[00:15:31 → 00:15:38]**

all the positive predictions that you made, which ones were correct. And then the second one is

**[00:15:38 → 00:15:46]**

recall. Out of all the true labels, how many of them did you correctly predict as being positive?

**[00:15:47 → 00:15:53]**

And you have this metric called the F1 score, which basically takes the harmonic mean of

**[00:15:53 → 00:15:59]**

precision and recall to just give you one number. So now you may wonder, you know, why do you need

**[00:15:59 → 00:16:08]**

all these metrics? So the short answer is that sometimes you have tasks and data sets where your

**[00:16:08 → 00:16:15]**

classes are very imbalanced. So for instance, you can have, I know, 99% of your data set that is a

**[00:16:15 → 00:16:21]**

positive label, and then only 1% of the data set, which is negative. And so here, if you take like

**[00:16:21 → 00:16:29]**

a metric like accuracy, it can be very misleading. Because if you have a model that would predict

**[00:16:29 → 00:16:35]**

everything as the majority class, then you will have a great classifier. But it's not the case.

**[00:16:35 → 00:16:44]**

So that's why precision and recall really play a role. So that's sort of the first one. Okay,

**[00:16:44 → 00:16:50]**

so now let's move to the second category of NLP tasks. So this one is the multi-classification

**[00:16:50 → 00:16:57]**

category. So you have an input text, and you predict multiple things. And we're illustrating

**[00:16:57 → 00:17:05]**

this with the NER task, which, as I mentioned, is about identifying the category of given words.

**[00:17:07 → 00:17:14]**

And so here, for instance, we want to identify a teddy bear as being an entity. I guess for that,

**[00:17:14 → 00:17:22]**

you would use classification metrics, but not at the sentence level, but more either at the token

**[00:17:22 → 00:17:29]**

level or at the entity type level. And by that, I mean, let's suppose you have a category,

**[00:17:31 → 00:17:37]**

let's say location, and you want to know how well you're predicting words in that category. So you

**[00:17:37 → 00:17:48]**

would typically aggregate these metrics as a function of that. Okay, let's go to the last

**[00:17:48 → 00:17:55]**

category, which is, as I mentioned, the most popular one. So this one is text in, text out.

**[00:17:56 → 00:18:03]**

So I'm illustrating this with the machine translation task, which is around translating

**[00:18:03 → 00:18:09]**

a text from a source language to a target language. So here you have the example with English to

**[00:18:09 → 00:18:18]**

French. So cute teddy bear is reading. So for that, I guess it's harder to get data sets,

**[00:18:18 → 00:18:26]**

because here you need to have pairs of text. So you have a very popular data set that's called

**[00:18:26 → 00:18:34]**

WMT, which stands for Workshop on Machine Translation. And that one contains a bunch of

**[00:18:34 → 00:18:40]**

paired sequences in different languages. So for instance, you have the English, French,

**[00:18:40 → 00:18:44]**

English, German coming from the European Parliament's data set, for instance.

**[00:18:45 → 00:18:52]**

Okay, so to evaluate those, to evaluate the performance of your model, it's actually a lot

**[00:18:52 → 00:19:00]**

more tricky, because as you can imagine, you can have many different ways to translate something.

**[00:19:01 → 00:19:09]**

I'm sure many of us in the room are bilingual, trilingual. So yeah, that's what is making it

**[00:19:09 → 00:19:19]**

this hard. So in the past, people have used several rule-based metrics to do that. So

**[00:19:19 → 00:19:27]**

one that you may have heard is BLUE. BLUE stands for Bilingual Evaluation Understudy,

**[00:19:27 → 00:19:35]**

and it is a measure of how well your translation stands with respect to a reference text.

**[00:19:35 → 00:19:43]**

Same story for ROUGE, which is actually a suite of metrics, but captures that in a different way.

**[00:19:44 → 00:19:49]**

And you will see that the machine learning community is funny, because BLUE, I'm not sure

**[00:19:49 → 00:19:58]**

if you know, French means blue, but ROUGE means red. So I guess they tried to add some fun in this.

**[00:19:58 → 00:20:07]**

But the problem with these metrics is that you always need a reference text. So you basically

**[00:20:07 → 00:20:18]**

need labels. And in practice, having labels is very cost expensive. It takes a lot of time,

**[00:20:18 → 00:20:25]**

a lot of money to get labels. And we will see later in the class that with the progress that

**[00:20:25 → 00:20:31]**

we have made in the LLM space, or that the community has made in the LLM space, we can

**[00:20:31 → 00:20:40]**

actually forego these reference-based metrics and go towards a more reference-free kind of metrics.

**[00:20:40 → 00:20:46]**

And we will see that later on. And then the last metric that I would say that people sometimes use

**[00:20:46 → 00:20:53]**

is called perplexity. And perplexity only looks at the probabilities that are output by the model.

**[00:20:54 → 00:21:00]**

And it basically quantifies how surprised the model is by its outputs.

**[00:21:02 → 00:21:07]**

So BLUE and ROUGE, the higher the better. Perplexity, the lower the better.

**[00:21:10 → 00:21:18]**

And I guess LLMs have been a kind of a hot topic since 2022.

**[00:21:19 → 00:21:29]**

But actually the field goes way back, way before that year. So in the 80s, we'll see it in a second,

**[00:21:29 → 00:21:36]**

but there's a class of models that were actually thought of even in the 80s. And in the 90s,

**[00:21:36 → 00:21:43]**

we had LSTMs that we'll see also in a second. But the problem was during that time,

**[00:21:43 → 00:21:49]**

we didn't have the internet, we didn't have a lot of compute. And I guess this was one of the limiting

**[00:21:49 → 00:21:59]**

factors which prevented these models from being trained. And then more recently, we've had

**[00:21:59 → 00:22:09]**

several advances. So Word2Vec was really one of the pioneering work in just computing meaningful

**[00:22:09 → 00:22:15]**

embeddings. And we'll see it in a second. And then of course, we had the Transformers, which were

**[00:22:16 → 00:22:22]**

part of a paper that was published in 2017, which is basically at the foundation of the models that

**[00:22:22 → 00:22:32]**

you see today. And then these models, they just were scaled up both by compute, but also in terms

**[00:22:32 → 00:22:39]**

of the data that was used to train them. And that's how LLMs were dubbed. And I guess these

**[00:22:39 → 00:22:50]**

are more like the 2020s. But yeah, I guess we'll see those. Cool. Any questions on, I guess, the high

**[00:22:50 → 00:23:04]**

level? Everyone good? Cool. So I guess the first question that I want to ask ourselves is what we

**[00:23:04 → 00:23:11]**

want to do is to have a model that handles text. But models, they understand numbers, they don't

**[00:23:11 → 00:23:18]**

really understand text. So we need to somehow do something with that text to make it more

**[00:23:19 → 00:23:26]**

quantifiable, something that a model can understand. So if you look at a sentence, for instance,

**[00:23:26 → 00:23:34]**

a cute teddy bear is reading, you first need to ask yourself, how can you cut this sentence

**[00:23:35 → 00:23:45]**

to pass it to a model? So this part is called tokenization. And what it entails is basically

**[00:23:45 → 00:23:53]**

cutting the text with respect to some arbitrary unit of text. So there are several ways of doing

**[00:23:53 → 00:24:00]**

this. I guess the first way is doing it completely arbitrarily. So here, for instance, you would have

**[00:24:00 → 00:24:07]**

a, that would be one unit of text, cute would be another unit of text, teddy bear would be another

**[00:24:07 → 00:24:14]**

one, and so on. And by the way, the unit of text is called a token, which is why the method is

**[00:24:14 → 00:24:26]**

called tokenization. Another way would be to just separate by words. But I guess we would have, you

**[00:24:26 → 00:24:35]**

know, always pros and cons. I guess one of the goals that we want to achieve is for us to then

**[00:24:35 → 00:24:44]**

be able to represent these tokens in a meaningful way. So one con with doing this at the word level

**[00:24:44 → 00:24:52]**

is you will end up with words that look similar, but that are actually considered as different tokens.

**[00:24:53 → 00:25:01]**

And I guess the limitation here is you will need to compute embeddings for these similar yet different

**[00:25:01 → 00:25:10]**

tokens and somehow make their embeddings similar. So I'll give you an example. So let's suppose I have

**[00:25:10 → 00:25:19]**

the word bear, and then you have another word plural form bears. So these two words, they are

**[00:25:19 → 00:25:25]**

very similar, just one is singular, the other one is plural. If we go ahead with the word level

**[00:25:25 → 00:25:33]**

tokenization, then we will end up with just two different entities, which are basically, yeah,

**[00:25:33 → 00:25:40]**

just considered as different. Same with run, and then runs, you know, variations of words.

**[00:25:42 → 00:25:53]**

So for that reason, people have kind of dug into a category of tokenizers that are called subword

**[00:25:53 → 00:26:02]**

tokenizers, which is around leveraging roots of words in order to find where the common

**[00:26:02 → 00:26:07]**

roots that we can find is in these words. For instance, for bear and bears, you would have

**[00:26:07 → 00:26:16]**

the bear particle that would be kind of shared. And so I guess the pro is that you get to leverage

**[00:26:17 → 00:26:23]**

the root of the words, but then the con here is that your sequence would be longer.

**[00:26:24 → 00:26:32]**

And we will see why this is a con. I guess later on, I guess I can give you a preview.

**[00:26:33 → 00:26:39]**

So the complexity of these models is also a function of the sequence length.

**[00:26:39 → 00:26:48]**

Okay, so the more tokens you have to process, the more time it would take for your model to run,

**[00:26:48 → 00:26:54]**

because it needs to basically process all these tokens. So that's one con. So pro is

**[00:26:54 → 00:27:02]**

it leverages the root of words. Con is it just makes your sequences longer.

**[00:27:02 → 00:27:07]**

Okay, you have a last category of kind of ways of tokenizing things, which is just going

**[00:27:07 → 00:27:15]**

at the character level, just like taking all characters. So here, I guess you and I, when we

**[00:27:15 → 00:27:24]**

write a message, we typically have sometimes misspellings. And with the subword way of

**[00:27:25 → 00:27:35]**

tokenizing things, you may not be able to recognize the word that has been misspelled.

**[00:27:36 → 00:27:42]**

And this is something that the character level tokenizer can, I guess, take into consideration.

**[00:27:43 → 00:27:49]**

But here, the problem is you have a sequence length that's much, much longer, which will make

**[00:27:49 → 00:27:56]**

your model, I guess, take much more time to process the sequence. So that's one con. And then

**[00:27:56 → 00:28:02]**

the other con is, I guess, when you want to represent each of these tokens, I guess,

**[00:28:03 → 00:28:10]**

it's very hard to know what a representation of a letter really means. Like, what does the

**[00:28:10 → 00:28:15]**

representation of the letter U mean? Very hard.

**[00:28:17 → 00:28:26]**

Cool. So I have just a quick recap. So word level is a super naive way, super simple way of,

**[00:28:27 → 00:28:34]**

I guess, dividing your text into arbitrary units. But then the problem is, as we mentioned,

**[00:28:34 → 00:28:40]**

we do not leverage the root of words. And I did not mention this, but there is a term.

**[00:28:41 → 00:28:49]**

Whenever you cut something, and then at inference time, when you want to make a prediction,

**[00:28:49 → 00:28:58]**

I guess one prerequisite that you have is that you need to have the token that you saw at training

**[00:28:58 → 00:29:06]**

time. You need to have it in your training set. And the problem is, let's suppose at inference time

**[00:29:06 → 00:29:11]**

you cut your text into words, and let's suppose you have not seen a word at training time,

**[00:29:12 → 00:29:19]**

you will need to mark it as unknown. And so this thing is called OOV, out of vocabulary.

**[00:29:20 → 00:29:29]**

So luckily, the sub-word level tokenizer mitigates that problem. So you have a lower risk of OOV,

**[00:29:29 → 00:29:37]**

but still you can have. And as we mentioned in terms of the pro, you leverage the roots of the words.

**[00:29:40 → 00:29:47]**

And then character level is robust to our misspellings and our casing errors. But the

**[00:29:47 → 00:29:54]**

problem is, it makes computations just much slower. And your sequences would be very, very long,

**[00:29:55 → 00:30:01]**

which will also make your inference time much higher.

**[00:30:03 → 00:30:06]**

That sounds good. I guess this is really the foundation of

**[00:30:06 → 00:30:09]**

how to handle things with text. But yeah, it doesn't make sense overall.

**[00:30:09 → 00:30:23]**

Cool. Okay, so now, what we did is we took an input text. What we did is we cut it into parts

**[00:30:23 → 00:30:29]**

that are basically tokens. So in order for our model to understand these tokens,

**[00:30:30 → 00:30:37]**

we need to find a representation for each of them. So here we're going to take a look at this. So

**[00:30:37 → 00:30:45]**

that's called word representation. In a more correct way, it should be token representation.

**[00:30:45 → 00:30:49]**

So we want to find a way to represent each of these tokens.

**[00:30:52 → 00:31:00]**

So the simple and naive way to do this would be to just assign a one-hot vector for each

**[00:31:01 → 00:31:08]**

word or for each token. So for instance, let's suppose we have a vocabulary of three tokens,

**[00:31:09 → 00:31:16]**

book, soft, and teddy bears. We would have, let's say, soft, that is a 1 0 0 vector,

**[00:31:16 → 00:31:23]**

teddy bear, that is, let's say, a 0 1 0 vector, and book, that is, let's say, a 0 0 1 vector.

**[00:31:24 → 00:31:30]**

So this is called the one-hot encoding, O-H-E, we typically see.

**[00:31:32 → 00:31:40]**

So cool. Yeah, this is a way to represent our tokens, but basically, what people want to do

**[00:31:40 → 00:31:47]**

is compare these tokens to basically see which ones are more similar to what other ones.

**[00:31:47 → 00:31:55]**

So a common similarity measure that people use is something called cosine similarity. I'm not sure

**[00:31:55 → 00:32:03]**

if you have heard of it. So we can think of it as just seeing what angle these vectors make

**[00:32:04 → 00:32:12]**

in the n-dimensional space. And if, I guess, they are pointing in the same direction, then

**[00:32:13 → 00:32:17]**

in the same direction, then maybe they're similar. Maybe if they're orthogonal, maybe they're

**[00:32:19 → 00:32:23]**

independent. And if they're completely opposite, then maybe they're opposite. That's

**[00:32:23 → 00:32:31]**

basically the mental model we want to go into. So the problem is, if you represent

**[00:32:31 → 00:32:39]**

your tokens in a one-hot fashion, you will end up with all your vectors being orthogonal to one another.

**[00:32:40 → 00:32:49]**

So that's the problem. So ideally, what we want is for tokens that mean the same or similar

**[00:32:49 → 00:32:57]**

to basically have a high similarity, and for tokens that are not similar, like

**[00:32:57 → 00:33:05]**

on like about different things, to be more like orthogonal. So here, just for illustrative purposes,

**[00:33:05 → 00:33:13]**

teddy bears are soft. So you want teddy bear and soft to be, I guess, with a high similarity.

**[00:33:14 → 00:33:18]**

And let's say teddy bear and book, which is kind of independent, you want them to be

**[00:33:18 → 00:33:25]**

closer to zero. So that's what you want. That's what you have with one-hot encoding, and that's

**[00:33:25 → 00:33:41]**

what you want. Oh, I see. The question is, why do you care about the norm?

**[00:33:44 → 00:33:53]**

So I guess cosine similarity is actually normalized by norms. So it's that product. Oh,

**[00:33:53 → 00:33:56]**

you mean, why did I just put that product here instead of the...

**[00:34:01 → 00:34:04]**

Oh, I see. And your question is, why do we not care about the norm?

**[00:34:06 → 00:34:12]**

Cool. I guess the viewers know the question. I guess these measures, they're all measures.

**[00:34:12 → 00:34:22]**

They're all ways to try to capture these kind of similarity things. So I guess, why do you not care

**[00:34:22 → 00:34:31]**

about the norm? I guess it's how people have tried to quantify that. I guess we need to see

**[00:34:31 → 00:34:36]**

how your vectors are trained and whether the norm would be indicative of something.

**[00:34:39 → 00:34:44]**

I guess the best answer I can give you is, I guess this is a measure. This is not the perfect measure.

**[00:34:45 → 00:34:51]**

People may use also that product as a measure, but I don't have a great answer for you.

**[00:34:52 → 00:34:57]**

Cool. But as long as you capture, I guess, how these vectors, they're

**[00:34:58 → 00:35:02]**

pointing, I guess typically what you care about is the angle between them.

**[00:35:03 → 00:35:07]**

But yeah, typically you don't really take into consideration the norm.

**[00:35:10 → 00:35:13]**

Cool. Any questions? Any other questions? Yeah.

**[00:35:13 → 00:35:43]**

Great question. So question is around size of vocabulary

**[00:35:43 → 00:35:47]**

and how that would inform the choice with respect to word, subword and how that changes

**[00:35:47 → 00:35:52]**

across languages. It's a great question. So I would say it really depends first of all on the

**[00:35:52 → 00:35:57]**

tasks that you're trying to achieve. If your task is just about one language, you will just

**[00:35:58 → 00:36:04]**

take that same language. You typically go with a subword tokenizer just because of the reasons

**[00:36:04 → 00:36:13]**

that we mentioned here. So I guess subwords is a nice trade-off between being able to identify

**[00:36:14 → 00:36:20]**

words by their roots, like leveraging that, but also running less into the OOV risk.

**[00:36:23 → 00:36:33]**

So in terms of the size, I know that people, they've tried different things. I think typically

**[00:36:33 → 00:36:39]**

for English, you would target something on the order of tens of thousands of vocabulary size.

**[00:36:39 → 00:36:47]**

But nowadays, the models, they're multilingual. They're also about codes. So you will see that

**[00:36:47 → 00:36:54]**

the vocabulary size now is sometimes on the order of hundreds of thousands. With respect to Chinese,

**[00:36:54 → 00:37:00]**

so I guess you have this difference in characters that you're using. So for Latin,

**[00:37:01 → 00:37:05]**

I guess it's the alphabet or a custom tool. But of course, for the other ones,

**[00:37:06 → 00:37:11]**

you'd have something similar, but in, I guess, the target language character.

**[00:37:13 → 00:37:18]**

So yeah, I would say order of magnitude tens of thousands for one language,

**[00:37:18 → 00:37:20]**

hundreds of thousands if it's like multilingual.

**[00:37:22 → 00:37:25]**

Yeah, these are the order of magnitude that you want to target for us.

**[00:37:28 → 00:37:29]**

Cool. Yeah.

**[00:37:35 → 00:37:44]**

Great question. So the question is, how do you get those embeddings? So it's actually the next

**[00:37:44 → 00:37:57]**

slide. So we're going to talk about this. Great. So, okay. So now that we know that the one-hot

**[00:37:57 → 00:38:04]**

encoding is not a good way to represent tokens, what we want to do is to learn those embeddings

**[00:38:04 → 00:38:12]**

from the data. So I mentioned that there was this paper that came out in the 2010s,

**[00:38:12 → 00:38:20]**

so I think it was 2013, that was called Vortuvec. And the reason why it was so popular is because

**[00:38:20 → 00:38:28]**

they showed a very intuitive and interpretable way of seeing these embeddings, because they were

**[00:38:28 → 00:38:32]**

saying something like, okay, king is to queen, what this is to that, like Paris is to France,

**[00:38:32 → 00:38:40]**

what Berlin is to Germany. So there was basically a way to make sense of the embeddings. So now the

**[00:38:40 → 00:38:48]**

question is, how did they do that? So they had two ways of computing these embeddings. So one way was

**[00:38:48 → 00:38:54]**

called continuous bag of words, the other one was called skip gram, but they all rely on the same

**[00:38:54 → 00:39:06]**

idea, which is let's just leverage text that we have, and then try to predict something that is

**[00:39:06 → 00:39:14]**

part of the text based on, let's say, the context. So for instance, continuous bag of words, the goal

**[00:39:14 → 00:39:21]**

is you take into consideration the words that are around a given target word, and your goal is to

**[00:39:21 → 00:39:30]**

predict that target word. And skip gram is kind of the opposite, you go from a target word and you

**[00:39:30 → 00:39:38]**

want to predict the words that are around it. So I guess this task is commonly called a proxy task,

**[00:39:39 → 00:39:47]**

because at the end of the day, in this exercise, what we care about is not necessarily to predict

**[00:39:47 → 00:39:54]**

the next word, or at least not yet. Our goal is to learn a representation of these words that are

**[00:39:54 → 00:40:04]**

meaningful. And so here the idea is, if you have a model that somehow knows how to predict,

**[00:40:04 → 00:40:12]**

let's say, the next word, then it means that your model has some understanding of how

**[00:40:12 → 00:40:20]**

language works, which is basically what you want. You basically want an embedding that is reflective

**[00:40:21 → 00:40:29]**

of, I guess, what language is, which is, you know, king and queen, or, you know, or similar,

**[00:40:29 → 00:40:33]**

you know, Paris and France, like this is the capital. You want to have these associations

**[00:40:34 → 00:40:36]**

embedded in the representation.

**[00:40:39 → 00:40:45]**

And let's go through a very simple example of what that looks like.

**[00:40:47 → 00:40:55]**

So here in our example, let's suppose that our proxy task is about predicting the next word.

**[00:40:55 → 00:41:07]**

So here what we take is a very vanilla neural network model, which basically receives a vector of size V,

**[00:41:09 → 00:41:19]**

has some multiplication and a bias term to get a hidden state, and then another set of multiplications

**[00:41:19 → 00:41:27]**

to get our final vector. So here it's basically a very simple neural network.

**[00:41:28 → 00:41:36]**

So the input is of size V, the hidden layer is of size D, which is typically much smaller than

**[00:41:36 → 00:41:41]**

the vocabulary. So vocabulary is typically like tens of thousands or hundreds of thousands. So D is

**[00:41:41 → 00:41:51]**

typically hundreds, like 768, for instance, is one example of dimension. So it's much, much smaller.

**[00:41:52 → 00:41:59]**

So what we're trying to do is to learn the word representation through this proxy task,

**[00:41:59 → 00:42:09]**

and what we're going to do is try to consider the words as inputs and predict the next word.

**[00:42:11 → 00:42:18]**

So let's go with the first word of the sequence. So, by the way, I use token and words interchangeably.

**[00:42:20 → 00:42:26]**

So let's suppose we have the word A, and we want to predict the next word, which is the word Qt.

**[00:42:28 → 00:42:37]**

So what we do is we take the word A, we take the one hot encoding representation,

**[00:42:37 → 00:42:42]**

and we pass it through the network. So here, if you're familiar with neural networks, so here you

**[00:42:42 → 00:42:50]**

have, I guess, a multiplication between, I guess, a matrix and this vector. So you have a hidden

**[00:42:50 → 00:42:59]**

state representation, which is a vector of size D. So here, let's suppose it's 0.2 and 0.9, so D equal 2.

**[00:42:59 → 00:43:06]**

And then you have, I guess, another pass here, and then you get, after a softmax, a set of probabilities,

**[00:43:07 → 00:43:17]**

which are around seeing what is the next word. So in this example, we have a vocabulary of size

**[00:43:18 → 00:43:26]**

6. So the first word is predicted with probability 0.2, and then you have the next word,

**[00:43:27 → 00:43:34]**

probability 0.2, second word 0.4, and then the other words are all 0.1 in this example.

**[00:43:36 → 00:43:45]**

So let's suppose that we want to somehow be able to maximize our prediction to be the second word

**[00:43:45 → 00:43:52]**

of the vocabulary, which is the 0.4. So we basically compare the prediction

**[00:43:53 → 00:43:59]**

with, I guess, 0 1 0 0 0, which is a representation of the second word of the vocabulary.

**[00:44:01 → 00:44:05]**

And then we, you know, do the backprop, we, you know, update the weights.

**[00:44:06 → 00:44:14]**

Not sure if everyone is familiar with that part, but the idea here is, once you obtain a prediction,

**[00:44:14 → 00:44:23]**

you compute a loss, so typically cross entropy, which will determine how far off you are from

**[00:44:23 → 00:44:30]**

the true answer. And based on that difference, you're going to update the weights in order to

**[00:44:30 → 00:44:38]**

make your prediction closer to the truth. So that's what you do. And then you repeat that

**[00:44:38 → 00:44:44]**

process. Let's suppose you take the word cute, which, as we said, is the second word in the

**[00:44:44 → 00:44:55]**

vocabulary. So the one-hop encoding representation is 0 1 0 0 0. So you go through that network.

**[00:44:55 → 00:45:01]**

You have a hidden state, like the vector is 0.8 and 0.4. You do that again. And what you want to

**[00:45:01 → 00:45:10]**

do is to predict the next token. Here's teddy bear. And so you see now your model in this example

**[00:45:11 → 00:45:17]**

is predicting the next word to be kind of like uniform, but you want to somehow maximize the

**[00:45:17 → 00:45:22]**

probability for teddy bear. So you go about doing this again and again for all the words.

**[00:45:23 → 00:45:31]**

And at the end of the day, you obtain a model that learns how to predict the next word,

**[00:45:32 → 00:45:38]**

which is basically the proxy task. And what you're going to do is to take the representation that

**[00:45:38 → 00:45:46]**

the model learns, which is the green units. So what happens now is every time you have a word,

**[00:45:47 → 00:45:55]**

you just represent that as a one-hot encoding representation. And you just multiply this

**[00:45:56 → 00:46:04]**

with these weights. And then you obtain the green representation. And that is your word representation.

**[00:46:09 → 00:46:10]**

Does that make sense? Yeah.

**[00:46:16 → 00:46:38]**

Great question. Yes, great question. So the question is about what does V correspond to and

**[00:46:38 → 00:46:44]**

why there's only six. So yes, in this example, we only have six possible words, which is basically

**[00:46:44 → 00:46:51]**

the vocabulary size, just like very kind of a tool example because in practice there's many more.

**[00:46:53 → 00:46:59]**

So I guess that's one of the challenges with language. So you can technically have many

**[00:46:59 → 00:47:07]**

variations of words, which is why if you take a word level way to divide your text into tokens,

**[00:47:07 → 00:47:12]**

you can end up with a vocabulary that's like very big because you need to account for all the

**[00:47:12 → 00:47:20]**

variations of given words. And the other thing that I want to point out is let's suppose you

**[00:47:20 → 00:47:25]**

have a vocabulary size of six and it's the six words that you saw at training time. But what

**[00:47:25 → 00:47:31]**

happens is if at inference time you have a word that you have not seen at training time. And so

**[00:47:31 → 00:47:41]**

the answer for that is typically what people do is they reserve a spot for what they call an unknown

**[00:47:41 → 00:47:50]**

token or out of vocabulary token, which is basically you can think of it as a bucket for

**[00:47:50 → 00:47:56]**

everything that we were not able to identify. So if let's suppose that in

**[00:47:56 → 00:48:02]**

France time you have a token that you were not able to identify, they will all take that

**[00:48:02 → 00:48:08]**

representation, which is the unknown token representation. And it's by the way something

**[00:48:08 → 00:48:17]**

that I guess the word level tokenizer has kind of trouble to do because you will have a much

**[00:48:17 → 00:48:23]**

bigger chance of having out of vocabulary tokens. Subword level will have a lower chance

**[00:48:23 → 00:48:29]**

and in character level I guess you don't have that problem. Does that answer your question?

**[00:48:38 → 00:48:56]**

Great, great question. So first question is when do you know when you're done?

**[00:48:57 → 00:49:03]**

So the thing with the proxy task is when you train your model, I guess your true objective is

**[00:49:03 → 00:49:09]**

to not really learn, I mean in this case, to learn how to predict the next word. Your objective

**[00:49:09 → 00:49:15]**

is to have meaningful representations, but what you can do is to somehow track the last function

**[00:49:16 → 00:49:21]**

for the proxy task that you're pursuing, but then also taking into consideration that this is not

**[00:49:21 → 00:49:29]**

necessarily your end goal. So I guess one very reasonable way of going about doing this is just

**[00:49:29 → 00:49:37]**

to wait until your model converges. So here what you do is you track the loss as a function of,

**[00:49:37 → 00:49:43]**

so there's this term epoch, just how many times your model sees the training set. And so you

**[00:49:43 → 00:49:49]**

compare these different curves and when this converges, this is typically like a good time to

**[00:49:49 → 00:49:55]**

stop the training process and just see if that makes sense. Depends on your downstream task of

**[00:49:55 → 00:50:02]**

course. But that's one. Okay, so your second question, sorry, can you repeat the second question?

**[00:50:04 → 00:50:22]**

Yeah, great question. So the question is how do you know when the generation

**[00:50:22 → 00:50:29]**

stops? I guess otherwise it will never stop. So yeah, exactly. So you have some spatial tokens,

**[00:50:29 → 00:50:34]**

typically you have end of sequence, end of sequence, so typically when you have the end

**[00:50:34 → 00:50:41]**

of sequence token generated then it's when it stops. All right, so second question was

**[00:50:43 → 00:50:49]**

what informs the size of the hidden layer? I would say it's a trade-off

**[00:50:50 → 00:50:58]**

because you want the embedding to be rich enough that it can be informative for your downstream

**[00:50:58 → 00:51:03]**

task. So for instance, if you want to somehow get an embedding of let's say your sentence

**[00:51:04 → 00:51:11]**

and if you want to let's say do a very very specialized task with a lot of different

**[00:51:11 → 00:51:16]**

outcomes, maybe you want a vector that really captures that. So maybe you want a bigger vector

**[00:51:16 → 00:51:23]**

but if you have a very simple task, maybe a smaller vector makes sense. So I guess the size

**[00:51:23 → 00:51:31]**

of your hidden dimension also impacts the complexity of whatever you're running after

**[00:51:31 → 00:51:36]**

because of course if you have longer vectors you'll have more computation so your inference

**[00:51:36 → 00:51:43]**

will be probably more expensive etc. So I guess there's a lot of factors. So I guess just to recap

**[00:51:43 → 00:51:50]**

one is how complicated your downstream task is, second one is how sensitive are you with

**[00:51:50 → 00:51:56]**

latency, cost, all these things. So it's really a trade-off but out there you would typically see

**[00:51:56 → 00:52:04]**

embeddings of hundreds or thousands. Of course these models they've been growing so

**[00:52:05 → 00:52:08]**

number may change but that's the order of magnitude that you're looking at.

**[00:52:09 → 00:52:14]**

Right, this is indeed empirical. I guess you can also rely on what others found

**[00:52:14 → 00:52:20]**

and just go from that. But 768 and these numbers are things that people typically take.

**[00:52:38 → 00:52:55]**

So the question is how can you distinguish words that are spelled the same but in different contexts?

**[00:52:55 → 00:53:02]**

So you're way ahead of me. So this is basically the basics and we're going to tackle methods

**[00:53:02 → 00:53:07]**

that can tackle these problems of just contextualizing the word in the sentence.

**[00:53:08 → 00:53:10]**

So we'll see that in a bit.

**[00:53:14 → 00:53:26]**

Cool, I'm not on time so I'll try to get moving. So now what we did was see how we could learn

**[00:53:27 → 00:53:36]**

representations of tokens. But I guess you may also want to get representations of

**[00:53:37 → 00:53:46]**

sentences or pieces of text. So one very naive way to do that with what we saw before

**[00:53:46 → 00:53:53]**

is to take something like the average of words, let's say, the word representations. But the

**[00:53:53 → 00:54:00]**

problem is you lose a lot of meaning, you lose the order, you lose... and I guess here I think

**[00:54:00 → 00:54:07]**

you pointed out very well the representations that you learn are token specific regardless of

**[00:54:07 → 00:54:17]**

where they're at. So that's why we have a class of models that aim at capturing the sequential

**[00:54:17 → 00:54:25]**

nature of how text appears. So we're going to talk about RNNs, which stands for Recurrent Neural

**[00:54:25 → 00:54:36]**

Network. So what RNNs do is instead of processing words one at a time, what they do is they keep

**[00:54:36 → 00:54:45]**

a hidden representation of the sentence so far and they consider tokens one at a time.

**[00:54:45 → 00:54:52]**

So as I mentioned before, this technique was actually introduced a fair amount of time ago,

**[00:54:52 → 00:55:01]**

so in the 80s. And what this model does is it takes into consideration the order at which

**[00:55:01 → 00:55:11]**

words appeared or tokens appeared. And so in this example, you start the processing at the very

**[00:55:12 → 00:55:19]**

beginning of the sentence. You have some dummy hidden states that is called A, typically noted

**[00:55:19 → 00:55:27]**

A or H. It's called a hidden state activation or even sometimes a context vector. And you have

**[00:55:27 → 00:55:38]**

some kind of a module that takes into account the hidden state so far and the word at time step T.

**[00:55:38 → 00:55:47]**

So here time step one. So here what it does is it takes in the meaning of the sentence so far

**[00:55:47 → 00:55:54]**

and takes into consideration the words that are happening now. And it produces an output vector

**[00:55:55 → 00:56:02]**

that here can be used to try to predict the next word. So for instance, here we have this hidden

**[00:56:02 → 00:56:10]**

state and this representation of the words that then you have some matrix multiplications in this

**[00:56:10 → 00:56:18]**

blue box. And you have an output vector that you try to train on predicting the next words.

**[00:56:20 → 00:56:31]**

And then you keep on doing that by keeping this hidden state, keeping track of this hidden state.

**[00:56:32 → 00:56:39]**

And so you repeat the process. And I guess the way you would interpret this hidden state is

**[00:56:40 → 00:56:45]**

it's a representation of the sequence process so far.

**[00:56:48 → 00:56:54]**

So the good thing with RNNs is now the word order matters.

**[00:56:55 → 00:57:01]**

And you're also able to encode the sentence in a more natural way.

**[00:57:03 → 00:57:10]**

So let's see roughly how it works. So we have the same favorite example. So Qt teddy bear is

**[00:57:10 → 00:57:18]**

reading. So you would have the token A. You find the one hot encoding vector. You pass it through

**[00:57:18 → 00:57:26]**

your network. You compute the hidden states. You try to predict Qt. But then you keep track of the

**[00:57:26 → 00:57:34]**

hidden states. And then you input that into another module. And then you also consider the next words.

**[00:57:34 → 00:57:40]**

So you consider not only the word itself but also the hidden states of I guess the sentence so far.

**[00:57:40 → 00:57:44]**

And you try to predict the next word again. And again and again.

**[00:57:47 → 00:57:50]**

So this is RNN.

**[00:57:51 → 00:57:52]**

So this is RNN.

**[00:57:54 → 00:58:02]**

So RNNs were used for a bunch of tasks and just like mapping that straight to the categories that

**[00:58:02 → 00:58:10]**

we saw before. For classification purposes, you can basically use the hidden states of

**[00:58:11 → 00:58:16]**

the last word in your sentence. For instance, if you want to predict the

**[00:58:16 → 00:58:23]**

review, like the sentiment of a review, you would take basically the last vector here

**[00:58:23 → 00:58:27]**

and try to project it into the space of the predictions or the labels that you want to

**[00:58:27 → 00:58:32]**

predict on. So for instance, if you want positive or negative, we basically project that vector into

**[00:58:32 → 00:58:37]**

that space. You can do that here. For multi-classification, so you would basically

**[00:58:37 → 00:58:45]**

have the representation of the token of interest and you would project that. Or for generation,

**[00:58:46 → 00:58:52]**

you would basically process the whole source text and then have

**[00:58:54 → 00:59:01]**

kind of a context vector aka activation vector aka hidden states at the end of your processing

**[00:59:02 → 00:59:07]**

which will then be used to decode the output prediction.

**[00:59:07 → 00:59:16]**

So this is how you would use an RNN for each of these tasks. So the reason why you have not

**[00:59:16 → 00:59:25]**

really heard of RNNs like these days is because they had some pros with a lot of cons. So one of

**[00:59:25 → 00:59:33]**

the cons is that the meaning of the sentence is basically solely encapsulated into this hidden

**[00:59:33 → 00:59:40]**

state. So you have this problem of long-range dependencies which basically

**[00:59:42 → 00:59:49]**

impacts your ability to quote-unquote remember what the models saw in the past,

**[00:59:50 → 00:59:56]**

which is why you have another class of models that try to build on RNNs. So this one is called

**[00:59:57 → 01:00:07]**

LSTMs, long short-term memory, and the goal of that extension is to have a way to somehow

**[01:00:07 → 01:00:12]**

keep track of the things that are quote-unquote important to remember

**[01:00:13 → 01:00:20]**

on top of the hidden state that we talked about. So here you have A of T which is your activation

**[01:00:20 → 01:00:29]**

So here you have A of T which is your activation, basically the sequence so far encoded in there,

**[01:00:29 → 01:00:36]**

and then you have another quantity that you track that is called the cell state. Let's go ahead and

**[01:00:36 → 01:00:47]**

note that C here. So this architecture aims at improving that piece but it was not perfect either.

**[01:00:47 → 01:00:58]**

So that was the main issue of RNN-based methods, which is that they have this issue of

**[01:00:58 → 01:01:03]**

forgetting what was in the past. So you will see in the literature that this phenomenon is called

**[01:01:04 → 01:01:10]**

vanishing gradient, and the reason why it's called that way, so I know we're kind of running out of

**[01:01:10 → 01:01:17]**

time, but I'm going to just explain that part. So in order for you to predict, let's say, the last

**[01:01:17 → 01:01:24]**

words, you're basically dependent on every hidden state that came before that.

**[01:01:28 → 01:01:36]**

So far so good? And so whenever you want to update the weights of your model to match

**[01:01:36 → 01:01:44]**

the prediction here with the actual prediction, when you do the back propagation, you somehow need

**[01:01:44 → 01:01:53]**

to take into account that the value here is basically not only a matter of this computation

**[01:01:53 → 01:01:58]**

but also this computation or this computation that basically happens in a sequential manner.

**[01:01:58 → 01:02:14]**

So you have this phenomenon of trying to, I guess, back propagate through time, but the problem is

**[01:02:16 → 01:02:20]**

in practice when you kind of write that down, so it's a very ugly formula, but when you write that

**[01:02:20 → 01:02:30]**

down, it ends up being a product of a bunch of quantities that can, so if it's greater than one,

**[01:02:30 → 01:02:36]**

then it's exploding. If it's less than one, it's vanishing, because if you multiply a lot of things

**[01:02:36 → 01:02:40]**

that are less than one, it just goes to zero. So I guess if you have something that you're trying

**[01:02:40 → 01:02:46]**

to update that goes to zero, you basically have trouble just like, you know, doing your updates.

**[01:02:46 → 01:02:51]**

So that's the high-level intuition. This is not the focus of this class, which is why I'm not going

**[01:02:51 → 01:02:59]**

into the detail of these ugly formulas, but I hope you get the idea that for remembering things from

**[01:02:59 → 01:03:11]**

the past, it's not doing a great job because of this sequential characteristic. Does that make sense?

**[01:03:11 → 01:03:17]**

Okay, I hope the next thing will make more sense, but before that, I'll just recap what we saw.

**[01:03:17 → 01:03:27]**

So our goal is to represent text. So we first started with representing words or tokens,

**[01:03:27 → 01:03:34]**

which was what we tried to do with Word2vec, and we saw that it was a good way to leverage

**[01:03:34 → 01:03:43]**

a proxy test to learn this representation, but we had a bunch of limitations, and one of them that

**[01:03:43 → 01:03:49]**

you mentioned was that it was not aware of the context, and also the word order didn't count.

**[01:03:51 → 01:03:59]**

And so you have this other class of methods that is able to take into consideration

**[01:03:59 → 01:04:05]**

the words, but then they have some trouble keeping track of things when the sequence gets

**[01:04:05 → 01:04:13]**

very long, and you have this problem of vanishing gradients or long-range dependencies. So whenever

**[01:04:13 → 01:04:18]**

you see this term, it's basically referring to that. And also another thing that I have not mentioned,

**[01:04:18 → 01:04:25]**

but the computations are very slow. So when you want to train these models at training time,

**[01:04:26 → 01:04:33]**

in order to predict this word, you basically need to compute all the hidden states before.

**[01:04:34 → 01:04:41]**

So when your sequence gets very long, it just takes a very long time.

**[01:04:42 → 01:05:00]**

So for all of these reasons, so for the fact that the model has trouble remembering things from the

**[01:05:00 → 01:05:08]**

past, people have tried having more direct connections between something and the thing

**[01:05:08 → 01:05:18]**

from the past, and this is the idea behind attention. So what attention does is it tries

**[01:05:18 → 01:05:24]**

to have a direct link between what we're trying to predict and something from the past.

**[01:05:26 → 01:05:33]**

So in this example, let's suppose I'm trying to translate an English sentence into a French one.

**[01:05:33 → 01:05:39]**

So here I guess the input sentence is given. I'm computing the hidden states. I'm processing

**[01:05:39 → 01:05:45]**

words one at a time. This is my traditional RNN. So A, Q, teddy bear is reading. So here I have

**[01:05:45 → 01:05:55]**

a hidden state that I'm then decoding. And you can imagine that when wanting to generate the next

**[01:05:56 → 01:06:06]**

word of my translation, it would be great if I knew what word I'm trying to predict.

**[01:06:07 → 01:06:15]**

Or in other words, it would be great if I could take a peek at a certain area of the input text.

**[01:06:16 → 01:06:22]**

So the idea behind attention is to have a direct link between what you're trying to predict

**[01:06:23 → 01:06:31]**

and things before. This is the idea behind attention. And so it was introduced in 2014.

**[01:06:31 → 01:06:39]**

And yeah, again, this is trying to kind of solve for these long-range dependencies issues.

**[01:06:42 → 01:06:48]**

And so yeah, this example wants to do that. And this concept is going to actually be key

**[01:06:48 → 01:06:55]**

for this class because we're going to see that the attention mechanism is

**[01:06:56 → 01:06:59]**

the thing that is going to make everything, I mean, most of the things work.

**[01:07:02 → 01:07:07]**

And this is actually the main principle that the transformer paper relies on.

**[01:07:08 → 01:07:13]**

So the transformer, which is the core architecture that we will see in this class,

**[01:07:14 → 01:07:21]**

has been introduced or was introduced in 2017 in this paper named Attention is All You Need.

**[01:07:22 → 01:07:27]**

So even from the title, you can see that the authors wanted to just rely on that part.

**[01:07:28 → 01:07:37]**

So what the authors tried to do was to move away from this sequential way of processing the text

**[01:07:38 → 01:07:45]**

and instead let the model just have direct connections with all parts of the text at once.

**[01:07:47 → 01:07:55]**

So that is called self-attention. So they tried that on translation tasks. And they just realized

**[01:07:55 → 01:08:02]**

that, you know, it was giving great results. So back to the example that we're still using,

**[01:08:02 → 01:08:10]**

a cute teddy bear is reading. Here, what we would say is that in order to compute

**[01:08:11 → 01:08:19]**

the representation of the token teddy bear, we're going to look at all the other tokens

**[01:08:19 → 01:08:29]**

in the sequence at once and directly with direct links. So I guess back to your question,

**[01:08:29 → 01:08:35]**

here we would have a representation of teddy bear that would be unique to the context that

**[01:08:35 → 01:08:41]**

it is part of. So back to your question about riverbank and robbing a bank, like here the bank

**[01:08:41 → 01:08:51]**

would have different representations. So this is the idea. I guess does the idea roughly make sense?

**[01:08:51 → 01:08:56]**

And again, this is called the self-attention mechanism, which, and how am I doing on time?

**[01:08:57 → 01:09:06]**

It's late. Okay, cool. So, okay, so this is the idea. So now I'm going to just introduce another

**[01:09:08 → 01:09:12]**

set of ideas, which is more terminology, but it's going to be very important.

**[01:09:12 → 01:09:20]**

So when you want to express something in terms of something else, we use the words key, the sorry,

**[01:09:20 → 01:09:30]**

query, key and value, Q, K and V. So in this example, our goal is to figure out

**[01:09:31 → 01:09:38]**

what other tokens is the query teddy bear more similar to. So in this example,

**[01:09:38 → 01:09:44]**

what other tokens is the query teddy bear more similar to? So here the question is,

**[01:09:44 → 01:09:51]**

okay, you have a query and you want to see what other tokens are most similar.

**[01:09:52 → 01:09:59]**

And so what you're going to do is to look at all the other tokens, which are basically composed

**[01:09:59 → 01:10:05]**

of keys and values. So you're going to compare the query to the key

**[01:10:06 → 01:10:14]**

to quantify how similar your query is to a given key and take the corresponding value.

**[01:10:16 → 01:10:20]**

So we'll see that in this example. So let's suppose you want to express teddy bear

**[01:10:20 → 01:10:24]**

in terms of everything else. What you're going to do is you're going to take the query teddy bear

**[01:10:25 → 01:10:33]**

and you're going to compare that query with all the other keys to see which element is most similar

**[01:10:34 → 01:10:39]**

and then weight the more similar ones and take their associated value.

**[01:10:41 → 01:10:48]**

So that's a very high level idea of how these things are. Of course, we're going to see

**[01:10:48 → 01:10:51]**

exactly how they work, but that's the general idea.

**[01:10:55 → 01:10:59]**

Okay, cool. And speaking of query and key and value, we will also see

**[01:11:01 → 01:11:07]**

that one benefit of expressing things this way is that you can express

**[01:11:09 → 01:11:14]**

doing this self-attention computation across the whole sequence in a matrix format.

**[01:11:16 → 01:11:22]**

And GPUs love matrices, so it's really made for the hardware that we have.

**[01:11:23 → 01:11:29]**

And I guess what I mentioned here can be expressed in the form of softmax

**[01:11:30 → 01:11:38]**

of the query and the key, which is basically a way to get some kinds of weights of

**[01:11:38 → 01:11:42]**

which values will be more important. So for instance, if a value is more important, you'll

**[01:11:42 → 01:11:46]**

have bigger weights and another one will be less important, you'll have a smaller weight

**[01:11:46 → 01:11:54]**

and you basically multiply that by the value. So don't worry, we'll have a detailed example

**[01:11:54 → 01:12:02]**

after, so if it still feels very, you know, high level fuzzy, don't worry, we'll have a detailed

**[01:12:03 → 01:12:09]**

walkthrough. And yes, so this is how it works. Okay, cool.

**[01:12:09 → 01:12:17]**

Cool. Any questions on what self-attention is? Yeah.

**[01:12:39 → 01:12:44]**

Great question. So the question is, what is value? What is key? I guess, how do you get those? What

**[01:12:44 → 01:12:49]**

do they mean? So first of all, I just want to say that these quantities, they're learned,

**[01:12:50 → 01:12:55]**

so you are not fixing them. But from an interpretation standpoint, you can interpret

**[01:12:55 → 01:13:04]**

that the key is there for you to figure out which one is most similar to the query. And the value

**[01:13:05 → 01:13:13]**

is the actual value that is associated with that, with that element. So here, you will have something

**[01:13:13 → 01:13:20]**

like, you want to express this in terms of all the values, so the weights in your weighted average

**[01:13:20 → 01:13:26]**

will be basically the dot product between, basically, between the query and the key,

**[01:13:26 → 01:13:33]**

and the value will be the actual vector that you will use. But again, these things are learned,

**[01:13:33 → 01:13:37]**

and there's something I've not mentioned, but you mentioned it correctly. So we're going to

**[01:13:37 → 01:13:43]**

actually do projections to obtain these quantities, and these projections are actually learned by the

**[01:13:43 → 01:13:59]**

model. Sounds good? Okay, cool. So with that, we have 15 minutes to talk about the architecture.

**[01:14:00 → 01:14:02]**

Okay, so

**[01:14:05 → 01:14:13]**

at a very high level, in order to make the self-attention mechanism happen, the authors

**[01:14:13 → 01:14:20]**

propose an architecture that is composed of two parts, an encoder, which is on the left side,

**[01:14:21 → 01:14:23]**

and a decoder, which is on the right side.

**[01:14:24 → 01:14:31]**

So the application that they have is translation. So what we'll go through the encoder is

**[01:14:32 → 01:14:38]**

the input text in your source language, and what is going to go through the decoder is the target

**[01:14:38 → 01:14:49]**

language that you're predicting. So the high level idea is you're going to compute meaningful

**[01:14:49 → 01:14:55]**

embeddings from your input text by passing them through the encoder,

**[01:14:57 → 01:15:04]**

and you want that self-attention mechanism to apply, meaning you want to compute representations

**[01:15:04 → 01:15:13]**

of each token as a function of others, and you do that by using a layer called the attention layer.

**[01:15:13 → 01:15:17]**

So multi-head attention layer, but multi-head is just doing this computation

**[01:15:19 → 01:15:23]**

in different ways to just allow the model to learn different representations or different

**[01:15:23 → 01:15:35]**

projections, but the idea here is you're going to input your input text, and all the tokens in your

**[01:15:35 → 01:15:42]**

input text are going to attend to one another. So for instance, a cute teddy bear is reading,

**[01:15:42 → 01:15:48]**

you are going to compute the representation of all the tokens in this text,

**[01:15:49 → 01:15:55]**

basically as a function of others, and you're going to do that with the encoder. So here with

**[01:15:55 → 01:16:02]**

the multi-head attention, and then you have a feedforward layer, which is just to kind of

**[01:16:02 → 01:16:08]**

let the model learn another kind of projection, and what you're going to obtain at the end

**[01:16:08 → 01:16:17]**

of your encoding process is rich representations of the tokens from the input sentence.

**[01:16:21 → 01:16:27]**

But now your goal is to actually translate the input sentence, so what you're going to do

**[01:16:29 → 01:16:35]**

is to start your translation with, let's suppose, the beginning of sentence token,

**[01:16:35 → 01:16:43]**

it's your first token, and what you're going to do is use all the representations from your

**[01:16:43 → 01:16:52]**

input sentence in order to figure out what to predict next. So this, what I just said, is the

**[01:16:54 → 01:16:59]**

cross-attention layer, which is the one that is the second source, this one,

**[01:17:00 → 01:17:05]**

which basically, you know, you see, I'm not sure if you see the arrows, but there are two arrows

**[01:17:05 → 01:17:10]**

coming from the encoder, one arrow coming from the decoder. Can anyone tell me what the

**[01:17:10 → 01:17:14]**

arrow from the decoder stands like represents? Is it query key or value?

**[01:17:14 → 01:17:15]**

Is it query key or value?

**[01:17:22 → 01:17:31]**

I guess there is one over three, 33% chance. Who wants to try? Is the key? Okay.

**[01:17:35 → 01:17:41]**

Query? Okay. So the way to think about it is you're trying to ask yourself,

**[01:17:42 → 01:17:52]**

what are the words from the input that matter, right? So basically, you want to know, given your

**[01:17:52 → 01:18:00]**

query, what are the elements from the inputs that matter? So here, this arrow is indeed the query,

**[01:18:00 → 01:18:07]**

because this is the thing that you want to figure out, and the keys and values are actually coming

**[01:18:07 → 01:18:16]**

from the encoder, which are basically coming from the input sequence. And then you have another

**[01:18:16 → 01:18:25]**

attention layer, which is this one, and that one is trying to figure out what other tokens of the

**[01:18:26 → 01:18:31]**

output sentence that you're decoding is going to be useful to predict the next token.

**[01:18:32 → 01:18:35]**

So let's suppose you, you know, start decoding, and you say

**[01:18:38 → 01:18:43]**

which is in French, to predict the next word, you want to basically figure out

**[01:18:44 → 01:18:51]**

where the tokens translated so far are going to be useful to predict the next word. So this is what

**[01:18:51 → 01:19:00]**

this attention layer is about, and it's called masked, because it only looks at the tokens

**[01:19:00 → 01:19:07]**

translated so far. It does not look at tokens that were not translated, because of course,

**[01:19:07 → 01:19:12]**

they were not translated, so there's no way, like on the right side of the token that you're trying

**[01:19:12 → 01:19:22]**

to predict. Cool. So at a very high level, you have this attention layer, which is present in

**[01:19:22 → 01:19:29]**

the encoder, which is present in the decoder, but it has several, I guess, use cases. So the

**[01:19:29 → 01:19:40]**

attention layer here aims at computing embeddings from the input sentence as a function of

**[01:19:40 → 01:19:46]**

themselves. And then the ones from the decoder, so the first one, the masked self-attention layer,

**[01:19:47 → 01:19:54]**

aims at expressing something as a function of everything that has been decoded so far.

**[01:19:56 → 01:19:59]**

And the second one, the cross-attention layer, tries to

**[01:20:00 → 01:20:03]**

express things as a function of what has been seen in the inputs.

**[01:20:05 → 01:20:13]**

So here, given that you are having direct links to different tokens,

**[01:20:13 → 01:20:20]**

you don't have this sense of order, because in the RNN, you were basically

**[01:20:20 → 01:20:27]**

expressing things one at a time, so you had some sense of the word order, but here you don't have

**[01:20:27 → 01:20:35]**

it, because it's like a direct link, which is why you have position encodings, which are there

**[01:20:35 → 01:20:42]**

to inform on the position of the word in the sequence. So we're not going to dig into that

**[01:20:42 → 01:20:49]**

today, but I just want to call that out. So at a very high level, and we're going to see this

**[01:20:49 → 01:20:56]**

in a detailed example, what we do is, in order to translate a sentence from source language to

**[01:20:56 → 01:21:03]**

target language, we're first going to tokenize the text, so dividing into arbitrary units.

**[01:21:03 → 01:21:08]**

We're going to learn an embedding for these tokens. So this is what the input embedding is about.

**[01:21:09 → 01:21:13]**

Then we're going to have to add some encoding with respect to the position.

**[01:21:14 → 01:21:20]**

We're not going to talk about it today, but just good to note. And then we go through the encoder.

**[01:21:22 → 01:21:29]**

So the encoder tries to figure out how to express things as a function of other things from the

**[01:21:29 → 01:21:37]**

inputs. So it does that in the multi-head attention layer, and then it goes through a feed-forward

**[01:21:37 → 01:21:44]**

neural network, which is just a way to just project the vectors, to just have some more degrees

**[01:21:44 → 01:21:51]**

of freedom to learn things. And then once you have these representations from the inputs,

**[01:21:51 → 01:21:59]**

you're then going to start your translation. So you start with the BOS token, and what you're

**[01:21:59 → 01:22:06]**

trying to do is figure out what the next word is. So you're going to see, okay, what are the words

**[01:22:06 → 01:22:11]**

that were translated so far that are useful for translation? So this is what the masked

**[01:22:11 → 01:22:17]**

multi-head attention layer does. And then you have another attention layer, which is about

**[01:22:18 → 01:22:25]**

expressing things as a function of what was in the inputs, which is the cross attention

**[01:22:26 → 01:22:31]**

layer over there. And then you have a feed-forward neural network to, again, give some more degrees

**[01:22:31 → 01:22:39]**

of freedom. And at the end of the day, you have a vector that you then go through Softmax,

**[01:22:40 → 01:22:44]**

and it just is a way for you to guess what is the next word.

**[01:22:46 → 01:22:49]**

So you have a vector of size, vocabulary size,

**[01:22:51 → 01:22:55]**

and you're going to use these values to determine what is your next word.

**[01:22:55 → 01:23:04]**

Easy, right? Any questions on this? Yeah.

**[01:23:09 → 01:23:13]**

All right. That's a great question. The question is, what does head mean?

**[01:23:15 → 01:23:21]**

So I guess I went too fast. I kind of ignored that part, but when you do the attention,

**[01:23:21 → 01:23:30]**

self-attention computation, you basically make queries interact with keys and then take the

**[01:23:30 → 01:23:38]**

corresponding value, but nothing prevents you from doing that several times. So the term head

**[01:23:39 → 01:23:45]**

is given to the projection matrices that you use to obtain the query key and value.

**[01:23:46 → 01:23:50]**

And when you have several heads, what you're doing is you're allowing your model

**[01:23:51 → 01:23:59]**

to learn different projections. So it's basically an additional degree of freedom for your model to

**[01:23:59 → 01:24:06]**

learn different associations between your vectors. So it's a great question. So typically, it will be

**[01:24:06 → 01:24:14]**

noted lowercase h, number of heads, and this is what this corresponds to. Does that answer your

**[01:24:14 → 01:24:25]**

question? Cool. Very cool. Okay, we have a lot to discuss, but

**[01:24:28 → 01:24:32]**

here I have a slide actually for this. So this is the multi-heads that you are mentioning. So

**[01:24:32 → 01:24:37]**

we're basically running the self-attention computation several times in parallel, again,

**[01:24:37 → 01:24:44]**

with different projection matrices that the model learns. So in case you have a computer vision

**[01:24:44 → 01:24:53]**

background, it is similar to having multiple filters in your convolution. So it's the same

**[01:24:53 → 01:25:09]**

idea, but it's different here. Great question. So the question is, are the projections different?

**[01:25:09 → 01:25:16]**

So we're typically not constraining things. We're just letting the model learn, but in practice it

**[01:25:16 → 01:25:22]**

just tends to learn different ways of saying the same thing. So yeah, typically there is no

**[01:25:22 → 01:25:28]**

constraint. Of course you have papers that dig into how about if you change this,

**[01:25:28 → 01:25:34]**

but typically you don't have any constraints. Cool.

**[01:25:34 → 01:25:42]**

Great. Okay, I will just mention one trick, another trick that transformer authors use.

**[01:25:42 → 01:25:48]**

So it's called label smoothing. Who has heard of label smoothing here?

**[01:25:51 → 01:26:01]**

Okay, so one new thing here is in NLP, when you want to predict what comes next, there's typically

**[01:26:01 → 01:26:09]**

more than one way. Like when you say what a great day, what a great lecture, what a great book,

**[01:26:09 → 01:26:15]**

what a great... There's always multiple choices, like there's more than one way of filling that gap.

**[01:26:15 → 01:26:23]**

So label smoothing is a technique that tries to intuitively address that. And what it does is

**[01:26:24 → 01:26:28]**

instead of saying, predict this word, a hundred percent is this one, there is no other words.

**[01:26:30 → 01:26:35]**

What it does is it says, okay, predict this word, but there's a chance it's not this word.

**[01:26:36 → 01:26:42]**

And in practice, what it does is it takes the one hot encoding and instead of saying it's a one zero

**[01:26:42 → 01:26:49]**

zero zero that you need to predict, it says it's actually one minus epsilon and then epsilon over

**[01:26:50 → 01:26:54]**

V minus one, I guess, is what you're trying to predict.

**[01:26:57 → 01:27:07]**

So in practice, it's a method that tends to make your model be more unsure. I get to be less sure

**[01:27:07 → 01:27:12]**

about this prediction because you always tell it, okay, try to predict this, but actually it's

**[01:27:12 → 01:27:19]**

possible it's not the correct value. But it's not the correct value. So it's not the correct value.

**[01:27:19 → 01:27:27]**

In practice, the authors see that it tends to improve metrics like blue, which is a kind of

**[01:27:27 → 01:27:34]**

proxymetric for translation tasks. So yeah, I think this method is pretty general for NLP.

**[01:27:34 → 01:27:43]**

So yeah, it's a good one to know. And with that, I think there's about 20-ish minutes left. So yeah,

**[01:27:43 → 01:27:49]**

Shervin is going to walk you through an end-to-end example. And with that, you

**[01:27:59 → 01:28:07]**

So I guess here we can think of this as something, I guess, some quantity. It's not defined.

**[01:28:07 → 01:28:14]**

So some quantity. And yeah, the delta is like one hot, if you want.

**[01:28:17 → 01:28:19]**

Something like this. Yeah, it can also be a constant.

**[01:28:20 → 01:28:22]**

Yeah, yeah.

**[01:28:32 → 01:28:39]**

So question is, is there a relation with explore and exploit? It's an interesting one.

**[01:28:42 → 01:28:44]**

So why would softmax give it for free, by the way?

**[01:28:45 → 01:28:53]**

Right, but I guess it was still... So I guess at the end of the day, what you're trying to do

**[01:28:53 → 01:28:59]**

is to compare your prediction with respect to the label. So I guess the question here is,

**[01:28:59 → 01:29:03]**

do you want to compare with 1, 0, 0, 0? Or do you want to compare with

**[01:29:04 → 01:29:09]**

something that is not 1, 0, 0? So I guess the softmax does not allow you to do that.

**[01:29:09 → 01:29:11]**

So I guess the softmax does not allow you to do that.

**[01:29:14 → 01:29:17]**

Exactly, yes. So I'm not sure if this was super clear, but this is actually the label. So

**[01:29:18 → 01:29:24]**

what we're trying to predict is not 1, 0, 0, but we change the label in a way that makes the model,

**[01:29:26 → 01:29:33]**

I guess, predict something that's less sure, I guess. Cool, thanks. And with that, yeah, Shervin.

**[01:29:34 → 01:29:39]**

Okay, great. Thank you, Afshin. And yes, so we saw basically how the transformer worked.

**[01:29:39 → 01:29:44]**

And now we're going to piece it all together with one specific example.

**[01:29:46 → 01:29:52]**

Okay, great. So let's take our favorite example again. So a cute teddy bear is reading and then

**[01:29:52 → 01:29:59]**

we'll go all together through each step. So first, we start with tokenization.

**[01:30:00 → 01:30:07]**

So as we said, we can use any arbitrary decomposition to decompose this into tokens.

**[01:30:08 → 01:30:15]**

And then as someone mentioned, you need to have some way to indicate the start and the end of a

**[01:30:15 → 01:30:21]**

sequence. So typically, this is done with the POS and EOS tokens. So you add them.

**[01:30:23 → 01:30:28]**

Okay, so now let's focus on the composition of each token representation.

**[01:30:28 → 01:30:35]**

So you have its embedding that is learned. And as Afshin mentioned, in order to have an idea of

**[01:30:35 → 01:30:40]**

what is the position of the words or the token, I should say, as part of the sequence, you have

**[01:30:40 → 01:30:47]**

some added information that is in the form of a position embedding. And here, the original paper

**[01:30:47 → 01:30:55]**

uses the convention of some sines and cosines that it adds additively to the representation.

**[01:30:55 → 01:31:02]**

So it's like an element-wise addition. Okay, great. So now you have the position-aware

**[01:31:02 → 01:31:10]**

embedding for your token. And you repeat that for each of your tokens. Okay, so now you can see

**[01:31:10 → 01:31:17]**

all of these embeddings in the format of a matrix, which is of size D model, which is the size of

**[01:31:17 → 01:31:23]**

your embeddings. And then the other dimension is the length of the sequence. And then you can

**[01:31:23 → 01:31:26]**

see the length of the sequence. So typically N.

**[01:31:29 → 01:31:37]**

So all make sense so far? Any questions on the inputs? Okay, great. So now we will send

**[01:31:38 → 01:31:44]**

this representation through the encoder. Okay, so as Afshin said, you have this concept of

**[01:31:44 → 01:31:50]**

self-attention. And the way you perform self-attention is that you take this input

**[01:31:51 → 01:32:01]**

and project it on three spaces. So you project it to the space WQ, you get queries. You project

**[01:32:01 → 01:32:08]**

the same embeddings in the space WK, you get keys. And you do the same for values, you get your values.

**[01:32:09 → 01:32:16]**

And then WQ, WK, and WV are learned by the model. They're basically projection matrices.

**[01:32:16 → 01:32:23]**

So far so good? Okay, so now with all of that in mind, you can apply the formula that Afshin

**[01:32:23 → 01:32:30]**

mentioned, that is the self-attention formula, which is softmax of QK transpose over square root

**[01:32:30 → 01:32:42]**

of DK times V, which gives you another matrix out of all of this. Now let's pause for a second and

**[01:32:42 → 01:32:50]**

look at how this computation is done in practice and what every step means.

**[01:32:52 → 01:32:59]**

So let's look at Q. When you compute Q, you project your embeddings into that space.

**[01:32:59 → 01:33:06]**

What do you obtain? You obtain a matrix where each row represents a given query.

**[01:33:07 → 01:33:13]**

When you say K transpose, it's basically the same kind of matrix, but transposed,

**[01:33:13 → 01:33:21]**

where each column represents the key representation of each token. Now let's mix them together with

**[01:33:22 → 01:33:31]**

matrix multiplication. So when you multiply each of them, you see that each row represents the

**[01:33:31 → 01:33:40]**

projection of the query over each key, such that when you take the

**[01:33:41 → 01:33:46]**

matrix multiplication and get the softmax of all of this, you get a probability distribution

**[01:33:46 → 01:33:53]**

of the projection of the query over keys for each query. Each line will have this.

**[01:33:55 → 01:34:00]**

And I don't know if anyone asked the question regarding why do we scale by

**[01:34:00 → 01:34:06]**

square root of DK? So it could be DQ as well because matrix multiplication,

**[01:34:07 → 01:34:14]**

like the dot product here, enforces the fact that DQ equals DK. And basically what you see is that

**[01:34:14 → 01:34:20]**

these dot products, as the dimension of key and queries grows, it will tend to grow as well. So

**[01:34:20 → 01:34:27]**

you want to normalize these dot products and this is why you divide by square root of the dimension

**[01:34:27 → 01:34:36]**

of keys. Okay, great. And then now you have your softmax of all of this and then you multiply it

**[01:34:36 → 01:34:45]**

with the matrix V. And this is what I've seen explained as having the query projected on the

**[01:34:45 → 01:34:52]**

space of keys and then multiplied by the corresponding value. So the value is the representation of the

**[01:34:52 → 01:35:00]**

corresponding key that we project on. So you end up with the weight sum of values for each query.

**[01:35:03 → 01:35:06]**

Okay, great. Does that make sense so far?

**[01:35:12 → 01:35:18]**

Okay, awesome. And someone asked, you know, what is the multi-head stuff? So you are right. It's

**[01:35:18 → 01:35:25]**

not just a single one time that it's done. It's actually done each time. And what you obtain is

**[01:35:25 → 01:35:33]**

like all of that is done in parallel. And at the end, you obtain each such matrices and you

**[01:35:33 → 01:35:40]**

concatenate them with respect to the columns. And at the end of this, you have another projection

**[01:35:40 → 01:35:47]**

matrix that you call WO that will project all of these back to the original dimension of embeddings.

**[01:35:49 → 01:35:56]**

So it's a way for a network to basically have a dimension invariant way to go from

**[01:35:57 → 01:36:05]**

like the original dimension back to the original one. Any questions? Yep.

**[01:36:05 → 01:36:20]**

So the question is regarding H. Is it possible to get the same result each time? And if you

**[01:36:20 → 01:36:24]**

concatenate the same thing, you know, will it be helpful? Did I get the question right?

**[01:36:27 → 01:36:33]**

So what makes it different? So it's the magic of gradient descent. So the network has an objective

**[01:36:33 → 01:36:39]**

function at the end. It has degrees of freedom. Its incentive is to build the representation that

**[01:36:39 → 01:36:44]**

will be helpful to learn the next word. So it doesn't have an incentive to copy the same thing

**[01:36:44 → 01:36:51]**

or do the same mechanism. And this is why in practice, you see the model converge towards

**[01:36:51 → 01:36:56]**

building different representations that it can then concatenate and then project into something

**[01:36:56 → 01:37:02]**

useful. So what makes it such that you don't have the same thing, nothing, like you don't have any

**[01:37:02 → 01:37:09]**

constraints, but the nature of the learning that you let the model have makes it do so in practice.

**[01:37:14 → 01:37:19]**

Any other questions? Yeah, and I know that is a great question. I mean,

**[01:37:19 → 01:37:23]**

it's like typically gradient descent does wonders.

**[01:37:23 → 01:37:31]**

Okay, great. So now that we have gone through the self-attention layer, you have another component

**[01:37:31 → 01:37:37]**

that is the FFM. And I think there was a question just here regarding how to choose the dimension of

**[01:37:37 → 01:37:43]**

the hidden layer with respect to the input and output. So when I've mentioned Word2Vec, typically

**[01:37:43 → 01:37:49]**

you have a smaller dimension than the input and output. But here, actually, the hidden layer is of

**[01:37:49 → 01:37:57]**

a bigger dimension than input and output. And the rationale for that is that you want to have enough

**[01:37:57 → 01:38:03]**

degrees of freedom for the model to learn useful representations. So it's a way to complexify the

**[01:38:03 → 01:38:12]**

features that you learn. And yeah, just in tune. Okay, great. And you don't have just one encoder

**[01:38:12 → 01:38:21]**

module. You have actually N of them, big N in the original paper. And at the end of all of this,

**[01:38:21 → 01:38:30]**

you have an encoded context-aware set of embeddings. And then each of these set of encoded embeddings

**[01:38:31 → 01:38:36]**

will be those that will be fed to the N decoders. So you have like a stacked

**[01:38:37 → 01:38:43]**

like a stacked succession of N encoders. You have a stacked succession of N decoders.

**[01:38:43 → 01:38:50]**

And the last representation of the encoder is what we feed to the cross-attention of each decoder.

**[01:38:54 → 01:39:01]**

So yeah, we're going to see that more in detail. So how do we even start the decoding process?

**[01:39:01 → 01:39:04]**

So you start with the BOS token, basically saying to the model,

**[01:39:05 → 01:39:13]**

hey, we need to predict the next word. Let's start. So what happens to the BOS token at the very

**[01:39:13 → 01:39:19]**

beginning? So you feed it to the decoder. And then similarly, as before, for an encoder, you have a

**[01:39:19 → 01:39:28]**

self-attention layer. And as she mentioned, the self-attention layer is causal. So the attention

**[01:39:28 → 01:39:34]**

will be done on the same token and the tokens that precede it. So on this first BOS token,

**[01:39:34 → 01:39:41]**

you don't see a difference because it will just attend to itself. But when you have other tokens

**[01:39:41 → 01:39:46]**

that you want to decode, you will have this difference in where you attend with respect to

**[01:39:46 → 01:39:53]**

the encoder. Okay, great. Goes through the self-attention layer. And then you have what

**[01:39:53 → 01:40:03]**

I mentioned to be the cross-attention that takes as keys and values these encoded embeddings as

**[01:40:03 → 01:40:09]**

inputs. And then the queries are those that come out of the self-attention layer.

**[01:40:12 → 01:40:17]**

Okay, great. And then once you do this cross-attention, you have, just like in the

**[01:40:17 → 01:40:24]**

encoder, an FFN component that makes the representation richer. Was there a question there?

**[01:40:24 → 01:40:33]**

No. And then at the very end, so you do all of that n times. And at the very end of the decoding

**[01:40:33 → 01:40:41]**

process, you have a linear projection and a softmax layer to turn the prediction of the next word

**[01:40:41 → 01:40:47]**

into a probability distribution over the vocabulary. Okay, great. So we saw how to

**[01:40:47 → 01:40:55]**

do that for the next word here. And basically, you do that again and again. So you have found

**[01:40:55 → 01:41:05]**

your next token, which is like a one-hot encoding of what you want. And then you take that embedding

**[01:41:05 → 01:41:11]**

and then put it back in the decoder and continue this process. And when do you stop?

**[01:41:13 → 01:41:14]**

It's a question for you all.

**[01:41:17 → 01:41:20]**

When you hit the EOS token, yeah. Yeah, exactly.

**[01:41:23 → 01:41:29]**

Okay, great. And with this process, it's basically how the authors of this original

**[01:41:30 → 01:41:35]**

like landmark paper did machine translation. So this is typically the use case that was presented.

**[01:41:37 → 01:41:38]**

Any questions?

**[01:41:45 → 01:41:53]**

Okay, awesome. And with that, thank you for your attention.

