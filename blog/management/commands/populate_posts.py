from typing import Any
from blog.models import Post, Category 
from django.core.management.base import BaseCommand
import random


class Command(BaseCommand):
    help="This commands insert post data"

    def handle(self, *args:Any, **options:Any):
        # #Delete exixting data
        Post.objects.all().delete()

        titles =[
    "The Future of AI",
    "Climate Change Solutions",
    "Remote Work Trends",
    "Quantum Computing Explained",
    "Renewable Energy Innovations",
    "Deep Learning Demystified",
    "Post-Pandemic Economic Outlook",
    "Blockchain in Finance",
    "Storytelling in Marketing",
    "Medical Technology Advances",
    "Space Exploration Challenges",
    "Psychology of Decision Making",
    "Evolution of Social Media",
    "The Art of Cooking",
    "Cultural Diversity in Society",
    "Sustainable Development Investments",
    "Globalization Impact",
    "Power of Mindfulness",
    "Online Learning Revolution",
    "Art and Technology Fusion",
  ]


        contents = [
           "Exploring the future of artificial intelligence and its impact on society. This includes advancements in automation, ethical considerations, and real-world applications transforming industries.",
           "Discovering solutions to combat climate change and protect the environment. From renewable energy adoption to sustainable policies, global efforts are shaping a greener future.",
           "Analyzing trends and challenges in remote work environments. Companies are redefining productivity, collaboration tools, and work-life balance in distributed teams.",
           "An introduction to the principles and applications of quantum computing. Its potential to solve complex computational problems could revolutionize science and technology.",
        "Investigating the latest innovations in renewable energy sources. Breakthroughs in solar, wind, and energy storage are accelerating the clean energy transition.",
         "Understanding the fundamentals of deep learning and neural networks. These technologies power modern AI systems such as image recognition and natural language processing.",
         "Examining the economic landscape in the aftermath of the COVID-19 pandemic. Governments and businesses are adapting to new financial realities and market shifts.",
          "Exploring the potential of blockchain technology in the financial sector. Decentralized systems are enhancing transparency, security, and digital transactions.",
          "Harnessing the power of storytelling to create compelling marketing campaigns. Emotional connection and brand authenticity play a crucial role in audience engagement.",
        "Highlighting breakthroughs and advancements in medical technology. Innovations in diagnostics, robotics, and telemedicine are improving patient care outcomes.",
        "Addressing the obstacles and opportunities in space exploration. Private and public sectors are collaborating to expand humanity’s reach beyond Earth.",
        "Exploring the psychological factors influencing decision-making processes. Cognitive biases and behavioral patterns significantly impact personal and professional choices.",
        "Tracing the evolution of social media platforms and their impact on society. These platforms influence communication, culture, and digital marketing strategies worldwide.",
        "Celebrating the art of cooking and culinary creativity. Fusion cuisines and modern techniques continue to redefine global food experiences.",
         "Promoting inclusivity and embracing diversity in modern communities. Equal opportunities and cultural understanding strengthen social harmony and growth.",
          "Investigating sustainable development initiatives and their impact on the future. Long-term strategies aim to balance economic growth with environmental responsibility.",
        "Examining the effects of globalization on local and global economies. Cross-border trade and cultural exchange reshape industries and job markets.",
         "Embracing mindfulness practices for enhanced well-being and productivity. Regular meditation and awareness techniques support mental clarity and resilience.",
        "Revolutionizing education through online learning platforms and resources. Digital classrooms and interactive tools make knowledge more accessible worldwide.",
         "Exploring the intersection of art, design, and technology in the digital age. Creative innovation is transforming user experiences and digital expression.",

   ]

        img_urls=[
    "https://picsum.photos/id/1/800/400",
    "https://picsum.photos/id/2/800/400",
    "https://picsum.photos/id/3/800/400",
    "https://picsum.photos/id/4/800/400",
    "https://picsum.photos/id/5/800/400",
    "https://picsum.photos/id/6/800/400",
    "https://picsum.photos/id/7/800/400",
    "https://picsum.photos/id/8/800/400",
    "https://picsum.photos/id/9/800/400",
    "https://picsum.photos/id/10/800/400",
    "https://picsum.photos/id/11/800/400",
    "https://picsum.photos/id/12/800/400",
    "https://picsum.photos/id/13/800/400",
    "https://picsum.photos/id/14/800/400",
    "https://picsum.photos/id/15/800/400",
    "https://picsum.photos/id/16/800/400",
    "https://picsum.photos/id/17/800/400",
    "https://picsum.photos/id/18/800/400",
    "https://picsum.photos/id/19/800/400",
    "https://picsum.photos/id/20/800/400",
]


        categories =Category.objects.all()

        for title, content, img_url in zip(titles, contents, img_urls):
          category= random.choice(categories)
          Post.objects.create(title=title ,content=content ,img_url=img_url,category=category)
          
        self.stdout.write(self.style.SUCCESS("Completed inserting data!"))

