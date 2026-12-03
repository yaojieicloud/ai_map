# CheckBoxHierarchyFilterHeight Property

| CheckBoxHierarchyFilterHeight Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the number of lines to show in the UI list box.

            This setting only has an effect if[HasFixedHeight](P_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_HasFixedHeight.md)istrue.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public int Height { get; set; }
```

##### Property Value
Type:Int32
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if the value is less than one. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CheckBoxHierarchyFilter Class](T_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)