# DataPropertyClass Enumeration

| DataPropertyClass Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
The different classes that a[DataProperty](T_Spotfire_Dxp_Data_DataProperty.md)can belong to.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)