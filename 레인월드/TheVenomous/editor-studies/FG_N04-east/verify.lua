local diag=rained.openLevel(assert(rained.scriptParams.room),true)
assert(not diag or not diag.hadUnrecognizedAssets,'unrecognized assets')
local width,height=rained.level.width,rained.level.height
assert(width==96 and height==54 and rained.cameras.getCount()==2)
local wanted={['FGN04 Vault Ribs']=true,['FGN04 Rear Racks']=true,['FGN04 Mother Bed']=true,['FGN04 Entrance Roots']=true,['FGN04 Bank Ferns']=true,['FGN04 East Root Fork']=true}
for _,prop in ipairs(rained.props.getProps()) do assert(wanted[prop.name],prop.name);wanted[prop.name]=nil end
assert(next(wanted)==nil,'missing room art')
local function open(x,y)
 local g=rained.cells.getGeo(x,y,1);return g==GEO_TYPE.AIR or g==GEO_TYPE.FLOOR
end
for _,p in ipairs({{8,30,1},{87,32,-1}}) do
 local x,y,dx=table.unpack(p);assert(rained.cells.getGeo(x,y,1)==GEO_TYPE.SHORTCUT_ENTRANCE)
 assert(rained.cells.hasObject(x-2*dx,y,1,OBJECT_TYPE.ENTRANCE))
 local count=0;for xx=x-1,x+1 do for yy=y-1,y+1 do if open(xx,yy) then count=count+1 end end end
 assert(count==1 and open(x+dx,y),'mouth')
end
local prev,minSpace,maxStep=nil,99,0
for x=10,85 do
 local y=48;while y>0 and not open(x,y) do y=y-1 end
 assert(y>20 and y<44,'landing missing at '..x)
 local space=0;while y-space>=0 and open(x,y-space) do space=space+1 end
 minSpace=math.min(space,minSpace)
 if prev then maxStep=math.max(math.abs(prev-y),maxStep) end;prev=y
end
assert(maxStep<=1 and minSpace>=3)
print('N04_CHECK_OK',width,height,'two cameras; six bespoke props; both mouths; max step',maxStep,'min clearance',minSpace)

