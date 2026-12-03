# IconRuleCollectionAddTopNRule Method (ConditionValue, Color, MarkerShape)

| IconRuleCollectionAddTopNRule Method (ConditionValue, Color, MarkerShape) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a top N rule to the end of the collection.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public IconRule AddTopNRule( ConditionValue value, Color color, MarkerShape shape )
```

##### Parameters
valueType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)A[ConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md), that has to evaluate to an integer.colorType:System.DrawingColorThe color of the icon rendered if the rule matches.shapeType:[Spotfire.Dxp.Application.VisualsMarkerShape](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)The shape of the icon rendered if the rule matches.
##### Return Value
Type:[IconRule](T_Spotfire_Dxp_Application_Visuals_Miniatures_IconRule.md)The rule that was added.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IconRuleCollection Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_IconRuleCollection.md)AddTopNRule Overload[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)