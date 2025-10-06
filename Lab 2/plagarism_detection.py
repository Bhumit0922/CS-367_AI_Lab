import heapq
from typing import List, Tuple, Set, Optional
import math

class Node:
    def __init__(self, state: Tuple[int, int], g: float = 0, h: float = 0, parent: 'Node' = None):
        self.state = state  # (idx1, idx2)
        self.g = g  # cost from start
        self.h = h  # heuristic cost to goal
        self.f = g + h  # total cost
        self.parent = parent
    
    def __lt__(self, other):
        return self.f < other.f

def edit_distance(char1: str, char2: str) -> float:
    """Calculate edit distance between two characters."""
    if char1 == char2:
        return 0
    else:
        return 1

def heuristic(state: Tuple[int, int], doc1: str, doc2: str) -> float:
    """Heuristic function - Manhattan distance to goal."""
    idx1, idx2 = state
    goal1, goal2 = len(doc1), len(doc2)
    
    # Manhattan distance to goal
    return abs(goal1 - idx1) + abs(goal2 - idx2)

def get_successors(node: Node, doc1: str, doc2: str) -> List[Node]:
    """Generate successor states."""
    idx1, idx2 = node.state
    successors = []
    
    # Possible moves: match/substitute, insert in doc1, insert in doc2
    if idx1 < len(doc1) and idx2 < len(doc2):
        # Match or substitute
        successors.append(Node((idx1 + 1, idx2 + 1), parent=node))
    
    if idx1 < len(doc1):
        # Insert in doc2 (skip character in doc1)
        successors.append(Node((idx1 + 1, idx2), parent=node))
    
    if idx2 < len(doc2):
        # Insert in doc1 (skip character in doc2)
        successors.append(Node((idx1, idx2 + 1), parent=node))
    
    return successors

def AStarPlagiarism(doc1: str, doc2: str) -> Optional[List[Tuple[int, int]]]:
    """A* algorithm for plagiarism detection."""
    start_state = (0, 0)
    goal_state = (len(doc1), len(doc2))
    
    # Create start node
    start_node = Node(start_state)
    start_node.h = heuristic(start_state, doc1, doc2)
    start_node.f = start_node.g + start_node.h
    
    # Priority queue (min-heap)
    open_list = []
    heapq.heappush(open_list, start_node)
    
    # Visited states
    visited = set()
    
    while open_list:
        # Pop node with lowest f
        node = heapq.heappop(open_list)
        
        # Skip if already visited
        if node.state in visited:
            continue
        
        # Mark as visited
        visited.add(node.state)
        
        # Check if goal reached
        if node.state == goal_state:
            # Reconstruct path
            path = []
            current = node
            while current is not None:
                path.append(current.state)
                current = current.parent
            return list(reversed(path))
        
        # Generate successors
        for successor in get_successors(node, doc1, doc2):
            idx1, idx2 = successor.state
            
            # Calculate g cost
            if idx1 < len(doc1) and idx2 < len(doc2):
                # Both indices are within bounds - calculate edit distance
                successor.g = node.g + edit_distance(doc1[idx1], doc2[idx2])
            else:
                # One index is out of bounds - penalty of 1
                successor.g = node.g + 1
            
            # Calculate heuristic and total cost
            successor.h = heuristic(successor.state, doc1, doc2)
            successor.f = successor.g + successor.h
            
            # Add to open list
            heapq.heappush(open_list, successor)
    
    return None

def calculate_similarity(path: List[Tuple[int, int]], doc1: str, doc2: str) -> float:
    """Calculate similarity score based on the alignment path."""
    if not path:
        return 0.0
    
    total_cost = 0
    max_possible_cost = max(len(doc1), len(doc2))
    
    # Calculate total edit cost along the path
    for i in range(len(path) - 1):
        curr = path[i]
        next_ = path[i + 1]
        
        if next_[0] == curr[0] + 1 and next_[1] == curr[1] + 1:
            # Diagonal move - match or substitution
            if curr[0] < len(doc1) and curr[1] < len(doc2):
                total_cost += edit_distance(doc1[curr[0]], doc2[curr[1]])
        else:
            # Horizontal or vertical move - insertion/deletion
            total_cost += 1
    
    similarity = 1 - (total_cost / max_possible_cost)
    return max(0.0, min(1.0, similarity))

def display_alignment(path: List[Tuple[int, int]], doc1: str, doc2: str):
    """Display the character alignment between two documents."""
    if not path:
        print("No alignment found.")
        return
    
    print("\nCharacter Alignment:")
    print("Doc1: ", end="")
    for i in range(len(path) - 1):
        curr = path[i]
        next_ = path[i + 1]
        
        if curr[0] < len(doc1):
            if next_[0] == curr[0] + 1 and next_[1] == curr[1] + 1:
                # Diagonal move
                if curr[1] < len(doc2) and doc1[curr[0]] == doc2[curr[1]]:
                    print(doc1[curr[0]], end="")  # Match
                else:
                    print(f"[{doc1[curr[0]]}]", end="")  # Substitution
            elif next_[0] == curr[0] + 1:
                print(f"<{doc1[curr[0]]}>", end="")  # Deletion from doc1
        else:
            print(" ", end="")
    print()
    
    print("Doc2: ", end="")
    for i in range(len(path) - 1):
        curr = path[i]
        next_ = path[i + 1]
        
        if curr[1] < len(doc2):
            if next_[0] == curr[0] + 1 and next_[1] == curr[1] + 1:
                # Diagonal move
                if curr[0] < len(doc1) and doc1[curr[0]] == doc2[curr[1]]:
                    print(doc2[curr[1]], end="")  # Match
                else:
                    print(f"[{doc2[curr[1]]}]", end="")  # Substitution
            elif next_[1] == curr[1] + 1:
                print(f"<{doc2[curr[1]]}>", end="")  # Deletion from doc2
        else:
            print(" ", end="")
    print()
    
    # Legend
    print("\nLegend:")
    print("plain char  : Perfect match")
    print("[char]     : Substitution")
    print("<char>     : Insertion/Deletion")

def get_user_input():
    """Get documents from user input."""
    print("A* Plagiarism Detection System")
    print("=" * 40)
    
    while True:
        print("\nChoose input method:")
        print("1. Enter text directly")
        print("2. Read from files")
        print("3. Use sample documents")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            return get_direct_input()
        elif choice == "2":
            return get_file_input()
        elif choice == "3":
            return get_sample_documents()
        elif choice == "4":
            print("Goodbye!")
            return None, None
        else:
            print("Invalid choice. Please try again.")

def get_direct_input():
    """Get documents from direct user input."""
    print("\nEnter Document 1:")
    doc1 = input().strip()
    
    print("\nEnter Document 2:")
    doc2 = input().strip()
    
    return doc1, doc2

def get_file_input():
    """Get documents from files."""
    try:
        file1 = input("Enter path to first document: ").strip()
        file2 = input("Enter path to second document: ").strip()
        
        with open(file1, 'r', encoding='utf-8') as f1:
            doc1 = f1.read().strip()
        
        with open(file2, 'r', encoding='utf-8') as f2:
            doc2 = f2.read().strip()
        
        print(f"\nDocument 1 loaded ({len(doc1)} characters)")
        print(f"Document 2 loaded ({len(doc2)} characters)")
        
        return doc1, doc2
    
    except FileNotFoundError:
        print("Error: One or both files not found.")
        return "", ""
    except Exception as e:
        print(f"Error reading files: {e}")
        return "", ""

def get_sample_documents():
    """Provide sample documents for testing."""
    samples = [
        {
            "name": "Identical documents",
            "doc1": "The quick brown fox jumps over the lazy dog",
            "doc2": "The quick brown fox jumps over the lazy dog"
        },
        {
            "name": "Similar with minor changes",
            "doc1": "Programming is the process of creating a set of instructions",
            "doc2": "Coding is the process of making a set of instructions"
        },
        {
            "name": "Completely different",
            "doc1": "Apple banana cherry date elderberry",
            "doc2": "Zebra xylophone watermelon violin ukulele"
        },
        {
            "name": "One is substring of another",
            "doc1": "Machine learning artificial intelligence",
            "doc2": "Machine learning"
        }
    ]
    
    print("\nSample Documents:")
    for i, sample in enumerate(samples, 1):
        print(f"{i}. {sample['name']}")
    
    while True:
        try:
            choice = int(input(f"\nChoose sample (1-{len(samples)}): "))
            if 1 <= choice <= len(samples):
                sample = samples[choice - 1]
                print(f"Selected: {sample['name']}")
                return sample["doc1"], sample["doc2"]
            else:
                print("Invalid choice. Please try again.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    """Main function to run the plagiarism detection system."""
    while True:
        doc1, doc2 = get_user_input()
        
        if doc1 is None:  # User chose to exit
            break
        
        if not doc1 or not doc2:
            print("Error: Both documents must have content.")
            continue
        
        print("\n" + "=" * 50)
        print("Processing documents...")
        print(f"Document 1 length: {len(doc1)} characters")
        print(f"Document 2 length: {len(doc2)} characters")
        
        # Run A* plagiarism detection
        path = AStarPlagiarism(doc1, doc2)
        
        if path:
            similarity = calculate_similarity(path, doc1, doc2)
            
            print("\n" + "=" * 50)
            print("RESULTS")
            print("=" * 50)
            print(f"Similarity Score: {similarity:.4f} ({similarity*100:.2f}%)")
            
            # Display alignment for shorter documents
            if len(doc1) <= 100 and len(doc2) <= 100:
                display_alignment(path, doc1, doc2)
            else:
                print("\nNote: Alignment display skipped for long documents.")
                print("Path length:", len(path))
            
            # Interpretation
            print("\nInterpretation:")
            if similarity >= 0.9:
                print(" Very high similarity - Potential plagiarism")
            elif similarity >= 0.7:
                print(" High similarity - Significant overlap")
            elif similarity >= 0.5:
                print("  Moderate similarity - Some common content")
            elif similarity >= 0.3:
                print(" Low similarity - Minor similarities")
            else:
                print(" Very low similarity - Likely original")
                
        else:
            print("No path found between documents.")
        
        # Ask if user wants to continue
        print("\n" + "=" * 50)
        continue_choice = input("Do you want to analyze another pair? (y/n): ").strip().lower()
        if continue_choice not in ['y', 'yes']:
            print("Thank you for using the Plagiarism Detection System!")
            break

if __name__ == "__main__":
    main()