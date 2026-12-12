# from sklearn.linear_model import Perceptron
# from sklearn.model_selection import train_test_split
# from sklearn.datasets import make_classification

# X, y = make_classification(
#     n_samples = 1000,
#     n_features = 10,
#     n_classes = 2,
#     n_clusters_per_class = 1,
#     random_state = 42
# )
# #Here n_classes creates a column containing values 0,1 for 1000 samples and gets stored in Y 
# X_train, X_test, Y_train, Y_test = train_test_split(X,y, random_state = 42)

# clf = Perceptron(
#     max_iter = 1000,
#     eta0 = 0.1,
#     random_state = 42,
#     shuffle = True,
#     tol = 1e-3
# )
# clf.fit(X_train, Y_train) #ON 10 Features values,either 0 or 1 Labels Gets predicted 
# accuracy = clf.score(X_test, Y_test)
# print(f"The accuracy is : {accuracy:.2f}")


