# IconRuleCollectionAddTopNRule Method (ConditionValue, Color, MarkerShape)

| IconRuleCollectionAddTopNRule Method (ConditionValue, Color, MarkerShape) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a top N rule to the end of the collection.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IconRuleCollection Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_IconRuleCollection.md)AddTopNRule Overload[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)