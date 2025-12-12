from transformers import BlenderbotTokenizer, BlenderbotForConditionalGeneration

class LocalChatModel:
    def __init__(self):
        model_name = "facebook/blenderbot_small-90M"
        self.tokenizer = BlenderbotTokenizer.from_pretrained(model_name)
        self.model = BlenderbotForConditionalGeneration.from_pretrained(model_name)

    def generate(self, message):
        inputs = self.tokenizer(message, return_tensors="pt")
        outputs = self.model.generate(**inputs, max_new_tokens=120)
        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)
