# DataSelectionScope Enumeration

| DataSelectionScope Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Specifies the scope of a[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md). 
            Determines which tables are affected by a setting a selection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)