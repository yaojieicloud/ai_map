# DataColumnName Property

| DataColumnName Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the name of the column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public string Name { get; set; }
```

##### Property Value
Type:String
## Exceptions

---

| Exception | Condition |
| --- | --- |
| NameArgumentException | Thrown if the name is null, the empty string or the length of the name is too long. |
| ArgumentException | Thrown if the name is null or if the name already exists in the collection. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumn Class](T_Spotfire_Dxp_Data_DataColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)