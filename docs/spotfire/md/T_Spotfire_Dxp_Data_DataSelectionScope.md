# DataSelectionScope Enumeration

| DataSelectionScope Enumeration | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Specifies the scope of a[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md). 
            Determines which tables are affected by a setting a selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] [ObsoleteAttribute("This scope is always TableGroup.")] public enum DataSelectionScope
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | TableGroup | 0 | The selection for a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)only affects related tables. |
|   | DataManager | 1 | The selection for a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)affects all tables in theDataManager. |

## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)