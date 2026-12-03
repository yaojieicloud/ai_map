# DataPropertyClass Enumeration

| DataPropertyClass Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
The different classes that a[DataProperty](T_Spotfire_Dxp_Data_DataProperty.md)can belong to.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public enum DataPropertyClass
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Document | 0 | The property is shared in the entire document. |
|   | Column | 1 | The property is for a specific[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md). |
|   | Table | 2 | The property is for a specific[DataTable](T_Spotfire_Dxp_Data_DataTable.md). |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)