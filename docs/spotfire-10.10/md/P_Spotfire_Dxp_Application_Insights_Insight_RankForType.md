# InsightRankForType Property

| InsightRankForType Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the rank of the type of insight. Used for sorting.Namespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected abstract int RankForType { get; }
```

##### Property Value
Type:Int32The rank. Negative in order to be sorted before recommended visualizations,

            positive to be sorted afterwards.
## Version Information

---

##### 
Supported in: 10.2, 10.1, 10.0
## See Also

---

##### Reference
[Insight Class](T_Spotfire_Dxp_Application_Insights_Insight.md)[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)