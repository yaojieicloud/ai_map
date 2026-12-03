# CrossTablePlotHeaderSizeCollectionItem Property

| CrossTablePlotHeaderSizeCollectionItem Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the element at the specified index.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public int this[ int index ] { get; set; }
```

##### Parameters
indexType:SystemInt32The zero-based index of the element to get.
##### Return Value
Type:Int32The element at the specified index.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | index is less than zero or index is equal to or greater than[Count](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_Count.md). |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CrossTablePlotHeaderSizeCollection Class](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot_HeaderSizeCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)