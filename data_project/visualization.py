import matplotlib.pyplot as plt

def plot_scores(df):
    plt.plot(df['Name'], df['Score'], marker='o')
    plt.title("User Scores")
    plt.xlabel("Name")
    plt.ylabel("Score")
    plt.grid()
    plt.show()