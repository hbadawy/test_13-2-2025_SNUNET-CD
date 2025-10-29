
import argparse as ag
import json




def get_parser_with_args(metadata_json='metadata.json'):
    parser = ag.ArgumentParser(description='Training change detection network')

    with open(metadata_json, 'r') as fin:
        metadata = json.load(fin)
        parser.set_defaults(**metadata)
        return parser, metadata

    return None


if __name__ == '__main__':
    parser, metadata = get_parser_with_args()
    opt = parser.parse_args()

    print(opt)
    print(metadata)
