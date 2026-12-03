# CrossTablePlotHeaderSizeCollectionItem Property

| CrossTablePlotHeaderSizeCollectionItem Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the element at the specified index.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CrossTablePlotHeaderSizeCollection Class](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot_HeaderSizeCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)