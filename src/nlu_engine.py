import torch
from transformers import pipeline
from sentence_transformers import SentenceTransformer, util
import PyPDF2
import io

class NLUEngine:
    """
    NLU Engine using a Transformer-based Zero-Shot Classifier for Intents
    and Sentence-Transformers for Semantic FAQ retrieval.
    """
    def __init__(self):
        # Zero-shot classification allows intent detection without specific training data
        # Using a fast, lightweight distilbert model
        self.classifier = pipeline(
            "zero-shot-classification",
            model="valhalla/distilbart-mnli-12-3" 
        )
        
        # Sentence Transformer for FAQ / Semantic similarity
        self.embedder = SentenceTransformer('sentence-transformers/paraphrase-TinyBERT-L6-v2')
        
        # Predefined intents based on our scope
        self.intents = [
            "account_access", 
            "billing_issue", 
            "security_config", 
            "privacy_request", 
            "api_integration",
            "feature_request",
            "general_greeting"
        ]
        
        # Knowledge Base for FAQs
        self.kb = [
            {"q": "How do I reset my password?", "a": "Go to Settings > Security > Reset Password or click 'Forgot Password' on login."},
            {"q": "Where is my invoice?", "a": "Invoices are available under Billing > History in your dashboard."},
            {"q": "How do I delete my data?", "a": "You can request data deletion under Privacy Settings or contact privacy@example.com."},
            {"q": "Does this work with Slack?", "a": "Yes, we offer a dedicated Slack integration in our Integrations marketplace."}
        ]
        self.kb_questions = [item['q'] for item in self.kb]
        self.kb_embeddings = self.embedder.encode(self.kb_questions, convert_to_tensor=True)
        
        # User-provided documents
        self.documents = []
        self.doc_embeddings = None

    def classify_intent(self, text: str):
        """Identifies the user's goal and confidence score."""
        result = self.classifier(text, candidate_labels=self.intents)
        return {
            "intent": result['labels'][0],
            "confidence": result['scores'][0]
        }

    def get_semantic_answer(self, query: str, threshold: float = 0.5):
        """Finds the most relevant FAQ answer or document snippet."""
        query_embedding = self.embedder.encode(query, convert_to_tensor=True)
        
        # Check KB first
        if self.kb_embeddings is not None:
            cos_scores = util.cos_sim(query_embedding, self.kb_embeddings)[0]
            best_idx = torch.argmax(cos_scores).item()
            if cos_scores[best_idx] > threshold:
                return self.kb[best_idx]['a']
        
        # Check documents
        if self.doc_embeddings is not None:
            cos_scores = util.cos_sim(query_embedding, self.doc_embeddings)[0]
            best_idx = torch.argmax(cos_scores).item()
            if cos_scores[best_idx] > threshold:
                return self.documents[best_idx]
        
        return None

    def add_text(self, text: str):
        """Add user-provided text as context."""
        self.documents.append(text)
        self.doc_embeddings = self.embedder.encode(self.documents, convert_to_tensor=True)

    def add_qa(self, question: str, answer: str):
        """Add a Q&A pair to the knowledge base."""
        self.kb.append({"q": question, "a": answer})
        self.kb_questions = [item['q'] for item in self.kb]
        self.kb_embeddings = self.embedder.encode(self.kb_questions, convert_to_tensor=True)

    def add_document(self, file_content: bytes, filename: str):
        """Extract text from uploaded document and add as context."""
        try:
            if filename.lower().endswith('.pdf'):
                pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_content))
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text()
                if not text.strip():
                    raise ValueError("No text could be extracted from the PDF. It may be image-based or corrupted.")
            elif filename.lower().endswith('.txt'):
                text = file_content.decode('utf-8')
            else:
                raise ValueError("Unsupported file type. Only PDF and TXT are supported.")
            
            self.add_text(text)
        except UnicodeDecodeError:
            raise ValueError("File encoding not supported. Please ensure TXT files are UTF-8 encoded.")
        except Exception as e:
            raise ValueError(f"Error processing file: {str(e)}")
