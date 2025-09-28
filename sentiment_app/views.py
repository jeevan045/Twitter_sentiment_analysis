from django.shortcuts import render
from textblob import TextBlob

def home(request):
    text = ""
    sentiment = ""
    confidence = 0
    emoji = ""
    
    if request.method == 'POST':
        text = request.POST.get('text', '')
        
        if text:
            blob = TextBlob(text)
            polarity = blob.sentiment.polarity
            
            if polarity > 0.1:
                sentiment = "Positive"
                emoji = "😊"
            elif polarity < -0.1:
                sentiment = "Negative"
                emoji = "😞"
            else:
                sentiment = "Neutral"
                emoji = "😐"
            
            confidence = abs(polarity) * 100
    
    context = {
        'text': text,
        'sentiment': sentiment,
        'confidence': round(confidence, 1),
        'emoji': emoji,
    }
    
    return render(request, 'index.html', context)