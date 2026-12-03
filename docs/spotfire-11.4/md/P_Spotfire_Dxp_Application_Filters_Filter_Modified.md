# FilterModified Property

| FilterModified Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Flag indicating whether the filter is modified.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Filter Class](T_Spotfire_Dxp_Application_Filters_Filter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)