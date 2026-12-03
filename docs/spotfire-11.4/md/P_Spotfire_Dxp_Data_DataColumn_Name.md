# DataColumnName Property

| DataColumnName Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the name of the column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumn Class](T_Spotfire_Dxp_Data_DataColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)