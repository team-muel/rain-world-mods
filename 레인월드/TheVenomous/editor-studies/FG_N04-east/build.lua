local dir=assert(rained.scriptParams.output)
local w,h=96,54
local path=dir..'/FG_N04.txt'
rained.newLevel(w,h,path);rained.level.borderLeft=5;rained.level.borderRight=5
rained.level.borderTop=5;rained.level.borderBottom=5;rained.level.tileSeed=628
rained.level.hasWater=false;rained.level.hasSunlight=true
local S,A,F=GEO_TYPE.SOLID,GEO_TYPE.AIR,GEO_TYPE.FLOOR
local function cell(x,y,l,t,m)
 if rained.level.isInBounds(x,y) then
  rained.cells.setGeo(x,y,l,t);if m then rained.cells.setMaterial(x,y,l,m) end
 end
end
local function box(a,b,c,d,l,t,m)
 for x=a,c do for y=b,d do cell(x,y,l,t,m) end end
end
local function height(x,points)
 for i=2,#points do
  local a,b=points[i-1],points[i];if x<=b[1] then
   return math.floor(.5+a[2]+(b[2]-a[2])*(x-a[1])/(b[1]-a[1])) end
 end
 return points[#points][2]
end
-- The west sill descends through the root curtain. The winding steel toe on
-- the east lifts the player to the outlet. Every landing is solid layer one.
local floor={{0,32},{16,32},{18,32},{21,34},{25,34},{28,37},{32,37},{35,40},{44,41},{54,41},{61,39},{68,39},{77,36},{82,34},{96,34}}
local roof={{0,22},{8,21},{14,15},{19,13},{22,15},{26,14},{32,10},{38,7},{54,5},{69,6},{78,12},{85,21},{96,23}}
for x=0,w-1 do
 for y=0,h-1 do for l=1,3 do cell(x,y,l,A) end end
 local f=height(x,floor);local r=height(x,roof)
 box(x,0,x,r,1,S,x<33 and 'Ridge' or 'ConcreteBricks')
 box(x,f,x,h-1,1,S,x<35 and 'Dirt' or x<68 and 'ConcreteBricks' or 'Rough Rock')
 if x<=5 or x>=90 then box(x,0,x,h-1,1,S,'Rough Rock') end
 -- Foreground footings with a downstage silhouette rather than level-wide bars.
 if x>28 and x<78 then
  local toe=height(x,{{28,40},{40,36},{56,38},{68,34},{78,37}})
  box(x,toe+4,x,49,3,S,'ConcreteBricks')
 end
end
-- Light-well reveal: barge-like wall edges descend into an empty bay.
for y=7,42 do
 local west=height(y,{{7,37},{15,31},{26,23},{42,16}})
 box(7,y,west,y,3,S,'Ridge')
 local east=height(y,{{7,75},{14,81},{25,86},{42,82}})
 box(east,y,91,y,3,S,'ConcreteBricks')
end
for i,v in ipairs(dofile('layers.lua')) do
 local n,x,y,width,hh,z=table.unpack(v)
 local p=rained.props.newProp(n,x,y,width,hh);p.depthOffset=z;p.seed=750+i;rained.props.addProp(p)
end
for _,v in ipairs({{8,30,1},{87,32,-1}}) do
 local x,y,dx=table.unpack(v)
 box(x-1,y-1,x+1,y+1,1,S,'Rough Rock')
 cell(x,y,1,GEO_TYPE.SHORTCUT_ENTRANCE)
 for i=1,3 do cell(x+dx*i,y,1,A) end
 rained.cells.addObject(x-dx,y,1,OBJECT_TYPE.SHORTCUT)
 cell(x-2*dx,y,1,S,'Rough Rock');rained.cells.addObject(x-2*dx,y,1,OBJECT_TYPE.ENTRANCE)
end
while rained.cameras.getCount()>0 do rained.cameras.removeCamera(rained.cameras.getCamera(1)) end
for _,c in ipairs({{1,12},{25,5}}) do rained.cameras.addCamera(rained.cameras.newCamera(c[1],c[2])) end
rained.level.save(path);print('SAVED',path)

