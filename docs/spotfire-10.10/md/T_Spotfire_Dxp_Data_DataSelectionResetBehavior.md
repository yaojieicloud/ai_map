# DataSelectionResetBehavior Enumeration

| DataSelectionResetBehavior Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Specifies the reset behavior of a[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md).
            This setting specifies what the value of a selection should be by default.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 7.11Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)