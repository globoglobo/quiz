import docx
import json
import re

def extract_questions_from_docx(file_path):
    """Extract questions and answers from a Word document"""
    doc = docx.Document(file_path)
    questions = []
    current_question = ""
    current_answer = ""
    
    for paragraph in doc.paragraphs:
        text = paragraph.text.strip()
        if not text:
            continue
            
        # Look for numbered questions (e.g., "1.", "2.", etc.)
        if re.match(r'^\d+\.', text):
            # If we have a previous question, save it
            if current_question and current_answer:
                questions.append({
                    "question": current_question,
                    "answer": current_answer
                })
            
            # Start new question
            current_question = text
            current_answer = ""
        elif current_question:
            # This is likely the answer to the current question
            if current_answer:
                current_answer += " " + text
            else:
                current_answer = text
    
    # Don't forget the last question
    if current_question and current_answer:
        questions.append({
            "question": current_question,
            "answer": current_answer
        })
    
    return questions

def main():
    # Extract questions from all three documents
    documents = [
        ("1. 500 Geography Quiz Questions.docx", "geography_data.json", "Geography"),
        ("2. 60 Football Quiz Questions.docx", "sports_data.json", "Football"),
        ("3. 60 Politics Quiz Questions.docx", "politics_data.json", "Politics")
    ]
    
    for doc_file, json_file, category in documents:
        try:
            print(f"\nExtracting {category} questions from {doc_file}...")
            questions = extract_questions_from_docx(doc_file)
            
            # Save to JSON file
            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(questions, f, indent=2, ensure_ascii=False)
            
            print(f"Extracted {len(questions)} questions from {doc_file}")
            print(f"Questions saved to {json_file}")
            
            # Show first few questions as example
            if questions:
                print(f"\nFirst 3 {category} questions extracted:")
                for i, qa in enumerate(questions[:3]):
                    print(f"{i+1}. Q: {qa['question']}")
                    print(f"   A: {qa['answer']}")
                    print()
                    
        except Exception as e:
            print(f"Error processing {doc_file}: {e}")
            print(f"Skipping {category} questions...")
    
    print("\nAll extractions completed!")

if __name__ == "__main__":
    main() 