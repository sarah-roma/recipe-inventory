## Book Table
| bookID | bookname | bookauthor |
|-|-|-|
|1| paul hollywood | how to bake |

## Categories Table
| categoryID | categoryname |
|-|-|
|1| cake | 
|2| pastry | 
|3| pies and tarts | 
|4| cookies and biscuits | 
|5| cupcakes and muffins | 
|6| traybakes |
|7| brownies |
|8| bread | 
|9| puddings |
|10| savoury |
|11| other |

## Ingredients Table
| ingredientID | ingredientname|
|-|-|
|1| flour | 
|2| eggs | 
|3| butter | 
|4| sugar | 
|5| eggs | 
|6| banana | 
|7| lemon | 
|8| biscoff | 
|9| cocoa powder | 
|10| chocolate | 
|11| vanilla | 
|12| yeast | 
|13| oil | 
|14| cornflour | 
|15| baking powder | 
|16| bicarbonate of soda | 
|17| cinnamon | 
|18| ginger | 
|19| fruit | 
|20| milk | 
|21| cream |

## Flavours Table
| flavourID | flavourname |
|-|-|
|1| chocolate | 
|2| vanilla | 
|3| caramel | 
|4| lemon | 
|5| fruit | 
|6| other |

## Status (enum, optional)
* favourite
* staple
* want to make

## Time (enum)
* short
* medium
* long

## Recipe Table
| recipeID | recipename | bookID | pagenumber | categoryID | ingredients | flavourID | difficulty | time | madebefore | status | tags | notes |
|-|-|-|-|-|-|-|-|-|-|-|-|-|
|1| basic white tin bread | 1 | 34 | 8 | | null | easy | long | false | null | loaf | null |
