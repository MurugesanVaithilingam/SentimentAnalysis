import pandas as pd
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
from sklearn.model_selection import train_test_split
import sys
import os
import pickle

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.preprocessing.cleaner import TextCleaner
from src.sentiment_analysis.analyzer import RecurrentSentimentModel

# Configuration
DATA_PATH = r"e:\ks Projects\sentimantal\data\training.1600000.processed.noemoticon.csv"
MODEL_SAVE_PATH = r"e:\ks Projects\sentimantal\models\lstm_sentiment.pt"
VOCAB_SAVE_PATH = r"e:\ks Projects\sentimantal\models\vocab.pkl"
BATCH_SIZE = 128
EPOCHS = 5
LEARNING_RATE = 0.001
SUBSET_SIZE = 100000  # Upgraded subset size as it is on GPU

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")

import re

# ... (imports remained same)

class SentimentDataset(Dataset):
    def __init__(self, texts, labels, vocab=None, max_len=64):
        self.texts = list(texts)
        self.labels = list(labels)
        self.max_len = max_len
        
        if vocab is None:
            self.vocab = {"<PAD>": 0, "<UNK>": 1}
            self.build_vocab()
        else:
            self.vocab = vocab
            
    def build_vocab(self):
        print("Building vocab...")
        idx = 2
        for text in self.texts:
            # Better tokenization: alphanumeric only + lowercase
            words = re.findall(r'\w+', str(text).lower())
            for word in words:
                if word not in self.vocab:
                    self.vocab[word] = idx
                    idx += 1
                    
    def text_to_sequence(self, text):
        words = re.findall(r'\w+', str(text).lower())
        sequence = [self.vocab.get(word, self.vocab["<UNK>"]) for word in words]
        if len(sequence) < self.max_len:
            sequence += [self.vocab["<PAD>"]] * (self.max_len - len(sequence))
        else:
            sequence = sequence[:self.max_len]
        return torch.tensor(sequence)

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, idx):
        text_seq = self.text_to_sequence(self.texts[idx])
        label = self.labels[idx]
        # Sentiment140: 0 -> Neg, 4 -> Pos. Map 4 to 1.
        target = 1 if label == 4 else 0
        return text_seq, torch.tensor(target)

def train():
    print(f"Loading dataset from {DATA_PATH}...")
    df = pd.read_csv(DATA_PATH, encoding='latin-1', header=None, usecols=[0, 5])
    
    # Balanced selection
    neg_df = df[df[0] == 0].sample(SUBSET_SIZE // 2)
    pos_df = df[df[0] == 4].sample(SUBSET_SIZE // 2)
    df = pd.concat([neg_df, pos_df]).sample(frac=1).reset_index(drop=True)
    
    texts = df[5].values
    labels = df[0].values
    
    X_train, X_test, y_train, y_test = train_test_split(texts, labels, test_size=0.1, random_state=42)
    
    print("Preparing data loaders...")
    train_dataset = SentimentDataset(X_train, y_train)
    test_dataset = SentimentDataset(X_test, y_test, vocab=train_dataset.vocab)
    
    train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True)
    test_loader = DataLoader(test_dataset, batch_size=BATCH_SIZE)
    
    # Save vocab
    os.makedirs(os.path.dirname(VOCAB_SAVE_PATH), exist_ok=True)
    with open(VOCAB_SAVE_PATH, 'wb') as f:
        pickle.dump(train_dataset.vocab, f)
        
    # Model Setup (Output dim changed to 2 for binary class)
    model = RecurrentSentimentModel(
        vocab_size=len(train_dataset.vocab),
        embedding_dim=128,
        hidden_dim=256,
        output_dim=2 # Binary Classification
    ).to(device)
    
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE)
    
    print("Starting training on GPU...")
    model.train()
    for epoch in range(EPOCHS):
        total_loss = 0
        for i, (texts_batch, labels_batch) in enumerate(train_loader):
            texts_batch, labels_batch = texts_batch.to(device), labels_batch.to(device)
            
            optimizer.zero_grad()
            outputs = model(texts_batch)
            loss = criterion(outputs, labels_batch)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()
            
            if i % 100 == 0:
                print(f"Batch {i}, Loss: {loss.item():.4f}")
            
        print(f"Epoch {epoch+1}/{EPOCHS}, Loss: {total_loss/len(train_loader):.4f}")
        
    print("Evaluating...")
    model.eval()
    correct = 0
    total = 0
    with torch.no_grad():
        for texts_batch, labels_batch in test_loader:
            texts_batch, labels_batch = texts_batch.to(device), labels_batch.to(device)
            outputs = model(texts_batch)
            _, predicted = torch.max(outputs.data, 1)
            total += labels_batch.size(0)
            correct += (predicted == labels_batch).sum().item()
            
    print(f"Accuracy: {100 * correct / total:.2f}%")
    
    print(f"Saving model to {MODEL_SAVE_PATH}...")
    torch.save(model.state_dict(), MODEL_SAVE_PATH)
    print("Training Complete!")

if __name__ == "__main__":
    train()

if __name__ == "__main__":
    train()
