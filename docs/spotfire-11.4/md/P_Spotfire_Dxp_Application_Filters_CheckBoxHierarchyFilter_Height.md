# CheckBoxHierarchyFilterHeight Property

| CheckBoxHierarchyFilterHeight Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the number of lines to show in the UI list box.

            This setting only has an effect if[HasFixedHeight](P_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_HasFixedHeight.md)istrue.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CheckBoxHierarchyFilter Class](T_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)