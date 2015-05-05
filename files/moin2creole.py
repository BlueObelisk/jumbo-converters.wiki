#!/usr/bin/python
import re
from sys import argv, exit


def page_wBlanksReplace(matchObj):
  # https://docs.python.org/release/2.7.9/library/re.html#module-contents
  # dashrepl
  link = matchObj.group(1)
  link = link.replace(" ", "_")
  if matchObj.group(2):
    link = "|".join(link, matchObj.group(2) )
  print link
  return '[' + link + "]"
  
if len(argv) <= 1 :
  # inFileName = 'JUMBO-Converters.wiki'
  # outFileName = 'JUMBO-Converters.wiki.creole'
  print "Usage:\n\t{} input.moin_wiki [output.creole]".format(argv[0])
  exit(1)
elif len(argv) == 2 :
  inFileName = argv[1]
  outFileName = argv[1]
elif len(argv) == 3 :
  inFileName = argv[1]
  outFileName = argv[2]
else:
  print "Usage:\n\t{} Moin_Page.wiki".format(argv[0])
  exit(1)


convertions={
  'bold':        (re.compile(r"'''(.+?)'''"),                     r'**\1**' ),
  'italics':     (re.compile(r"(?<!')''([^'].+?[^'])''(?!')"),    r'//\1//' ),
  'mono':        (re.compile(r"`(.+?)`"),                         r'##\1##' ),
  'link_woName': (re.compile(r'(?<!\[)\[([^ \"\]]+?)\](?!\])'),   r'[[\1]]'),
  'link_wName':  (re.compile(r'(?<!\[)\[([^ \"\]]+?) ([^\]]+?)\](?!\])'), r'[[\1|\2]]'),
  'toc':         (re.compile(r'\[\[TableOfContents\]\]'),         r'<<toc>>'),
  'image':       (re.compile(r'\[\[Image\(([^)]+)\)\]\]'),        r'{{images/\1}}'),
  'file':        (re.compile(r'\[\[File\(([^)]+)\)\]\]'),         r'[[files/\1|\1]]'),
  '<br>':        (re.compile(r'\[\[(br|BR)\]\]'),                 r'\\')
}

page_wBlanks = re.compile(r'(?<!\[)\["([^"\]]+?)"\s*?([^\]]*?)\](?!\[)')

with open(inFileName, 'r') as inFile:
  lines = []
  for line in inFile:
    if page_wBlanks.search(line):
      print "page_wBlanks"
      line = page_wBlanks.sub( page_wBlanksReplace, line)
    for conv in convertions:
      if convertions[conv][0].search(line):
        print conv
        line = convertions[conv][0].sub(convertions[conv][1], line)
    lines.append(line)


with open(outFileName, 'w') as outFile:
  for line in lines:
    outFile.write(line)