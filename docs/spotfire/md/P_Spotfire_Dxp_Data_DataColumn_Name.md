# DataColumnName Property

| DataColumnName Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the name of the column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataColumn Class](T_Spotfire_Dxp_Data_DataColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)