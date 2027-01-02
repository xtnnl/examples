"""Вычисляет ответы без сети. Можно менять учебные events в cases/."""
from lab import sample, select

if __name__ == "__main__":
    args, case = select()
    state = {}
    for i, event in enumerate(case.events):
        if args.case == "cloud":
            result = case.review(event, state, sample(case, i)[0])
        else:
            result = case.review(event, state)
        print(i + 1, result)
