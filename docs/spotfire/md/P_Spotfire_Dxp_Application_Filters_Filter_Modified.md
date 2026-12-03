# FilterModified Property

| FilterModified Property | Spotfire 15.1 API Reference |
| --- | --- |
Flag indicating whether the filter is modified.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Modified { get; }
```

##### Property Value
Type:Boolean
## Remarks

---
A filter working on in-memory data is considered to be modified if its[filtered rows](P_Spotfire_Dxp_Application_Filters_Filter_FilteredRows.md)IndexSet is not full.

            If the data table is external the filter is considered modified if the user has changed it.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Filter Class](T_Spotfire_Dxp_Application_Filters_Filter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)