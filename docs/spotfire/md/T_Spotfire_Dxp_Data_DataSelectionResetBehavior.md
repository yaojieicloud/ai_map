# DataSelectionResetBehavior Enumeration

| DataSelectionResetBehavior Enumeration | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Specifies the reset behavior of a[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md).
            This setting specifies what the value of a selection should be by default.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] [ObsoleteAttribute("Changing ResetBehavior is not supported")] public enum DataSelectionResetBehavior
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Fill | 0 | All rows are included in the selection by default. The filter selection uses this behaviour. |
|   | Clear | 1 | No rows are included in the selection by default. The highlight and marked selections uses this behaviour. |

## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)