local d=rained.openLevel(assert(rained.scriptParams.room),true)
assert(not d or not d.hadUnrecognizedAssets)
assert(rained.level.width==76 and rained.level.height==82 and rained.cameras.getCount()==2)
local wanted={['FGN03 Heartwood']=true,['FGN03 Cleft Bark']=true,['FGN03 Outer Husk']=true}
for _,p in ipairs(rained.props.getProps()) do wanted[p.name]=nil end
assert(next(wanted)==nil)
for _,p in ipairs({{67,16,69},{67,61,69},{8,62,6}}) do
 assert(rained.cells.getGeo(p[1],p[2],1)==GEO_TYPE.SHORTCUT_ENTRANCE)
 assert(rained.cells.hasObject(p[3],p[2],1,OBJECT_TYPE.ENTRANCE))
end
print('N03_CHECK_OK')
