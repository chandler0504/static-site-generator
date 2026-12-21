from queue import Empty
from textnode import TextNode,TextType






def _walk_nodes(old_nodes,delimter,text_type,i):
    #recurses through the oridinal nodes
    if len(old_nodes) == i:
        return []
    if old_nodes[i].text_type != TextType.TEXT:
        return [old_nodes[i]]+_walk_nodes(old_nodes,delimter,text_type,i+1)
    pieces =old_nodes[i].text.split(delimter)
    if len(pieces)%2==0:
        raise Exception("Missing closing delimiter")
    return _walk_pieces(pieces, text_type,0)+_walk_nodes(old_nodes,delimter,text_type,i+1)

def _walk_pieces(pieces,text_type,j):
    #recurses through the pieces of one split node
    if len(pieces) == j:
        return []
    if pieces[j] == "":
        return _walk_pieces(pieces,text_type,j+1)
    if j%2 ==0:
        return [TextNode(pieces[j],TextType.TEXT)]+_walk_pieces(pieces,text_type,j+1)
    return [TextNode(pieces[j],text_type)]+_walk_pieces(pieces,text_type,j+1)
