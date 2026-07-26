import os

class MarkovModel:
    def __init__(self):
        self.first_possible_words = {}
        self.second_possible_words = {}
        self.transitions = {}

    @staticmethod
    def _expand_dict(dictionary, key, value):
        if key not in dictionary:
            dictionary[key] = []
        dictionary[key].append(value)

    @staticmethod
    def _get_next_probability(items):
        probability_dict = {}
        total = len(items)
        for item in items:
            probability_dict[item] = probability_dict.get(item, 0) + 1
        for key, count in probability_dict.items():
            probability_dict[key] = count / total
        return probability_dict

    def train(self, train_data_path):
        if not os.path.exists(train_data_path):
            raise FileNotFoundError(train_data_path)

        with open(train_data_path, 'r', encoding='utf-8') as file:
            for line in file:
                tokens = line.rstrip().lower().split()
                tokens_length = len(tokens)
                for i in range(tokens_length):
                    token = tokens[i]
                    if i == 0:
                        self.first_possible_words[token] = self.first_possible_words.get(token, 0) + 1
                    else:
                        prev_token = tokens[i - 1]
                        if i == tokens_length - 1:
                            self._expand_dict(self.transitions, (prev_token, token), 'END')
                        if i == 1:
                            self._expand_dict(self.second_possible_words, prev_token, token)
                        else:
                            prev_prev_token = tokens[i - 2]
                            self._expand_dict(self.transitions, (prev_prev_token, prev_token), token)

        self._normalize()

    def _normalize(self):
        total_first_words = sum(self.first_possible_words.values())
        if total_first_words > 0:
            for key in self.first_possible_words:
                self.first_possible_words[key] /= total_first_words

        for prev_word, values in self.second_possible_words.items():
            self.second_possible_words[prev_word] = self._get_next_probability(values)

        for word_pair, values in self.transitions.items():
            self.transitions[word_pair] = self._get_next_probability(values)

    def next_word(self, tpl):
        if isinstance(tpl, str):
            return list(self.second_possible_words.get(tpl, {}).keys())
        if isinstance(tpl, tuple):
            return list(self.transitions.get(tpl, {}).keys())
        return []
