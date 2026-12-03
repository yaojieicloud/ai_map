# InsightSameAs Method

| InsightSameAs Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Determines whether the specified objects are the same insight.Namespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract bool SameAs( Insight obj )
```

##### Parameters
objType:[Spotfire.Dxp.Application.InsightsInsight](T_Spotfire_Dxp_Application_Insights_Insight.md)The other insight.
##### Return Value
Type:Booleantrueif the specified objects are the same; otherwise,false.
## Remarks

---
The implementation may accept slight differences, such as numeric strength of the insight.
## Version Information

---

##### 
Supported in: 10.2, 10.1, 10.0
## See Also

---

##### Reference
[Insight Class](T_Spotfire_Dxp_Application_Insights_Insight.md)[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)