# InsightCompareTo Method

| InsightCompareTo Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Compares the current instance with another object of the same type and returns an integer that indicates whether the current instance precedes, follows, or occurs in the same position in the sort order as the other object.Namespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public int CompareTo( Object obj )
```

##### Parameters
objType:SystemObjectAn object to compare with this instance.
##### Return Value
Type:Int32A value that indicates the relative order of the objects being compared. The return value has these meanings: Value Meaning Less than zero This instance precedesobjin the sort order. Zero This instance occurs in the same position in the sort order asobj. Greater than zero This instance followsobjin the sort order.
##### Implements
IComparableCompareTo(Object)
## Version Information

---

##### 
Supported in: 10.2, 10.1, 10.0
## See Also

---

##### Reference
[Insight Class](T_Spotfire_Dxp_Application_Insights_Insight.md)[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)