# DataPropertyClass Enumeration

| DataPropertyClass Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The different classes that a[DataProperty](T_Spotfire_Dxp_Data_DataProperty.md)can belong to.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)