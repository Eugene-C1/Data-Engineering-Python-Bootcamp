# TopologiclaSorter is for when you have a bunch of tasks, and some tasks must be done before others
# it figures out the correct order to do them so nothing breaks

from graphlib import TopologicalSorter

ts = TopologicalSorter[str]()

def main() -> None:
    ts.add('compile', 'fetch_sources')
    ts.add('test', 'compile')
    ts.add('package', 'test')
    ts.add('deploy', 'package')
    ts.add('fetch_sources')

    order = list(ts.static_order())
    print('Execution order:', order)

if __name__ == '__main__':
    main()