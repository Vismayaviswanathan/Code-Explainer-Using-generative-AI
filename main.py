from modules.explain import explain_code
from modules.complexity import analyze_complexity
from modules.optimize import suggest_optimizations
from modules.compare import compare_codes

def main():
    print("🔍 AI Code Explainer")
    print("1. Explain Code")
    print("2. Analyze Complexity")
    print("3. Suggest Optimizations")
    print("4. Compare Two Code Snippets")
    choice = input("Choose an option (1-4): ")

    if choice == "1":
        code = input("Paste your code:\n")
        print("\n🧠 Explanation:\n", explain_code(code))

    elif choice == "2":
        code = input("Paste your code:\n")
        print("\n📊 Complexity Analysis:\n", analyze_complexity(code))

    elif choice == "3":
        code = input("Paste your code:\n")
        print("\n💡 Optimization Suggestions:\n", suggest_optimizations(code))

    elif choice == "4":
        code1 = input("Paste first code snippet:\n")
        code2 = input("Paste second code snippet:\n")
        print("\n⚖️ Code Comparison:\n", compare_codes(code1, code2))

    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()