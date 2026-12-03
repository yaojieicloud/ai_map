# DataFunctionNameHandling Enumeration

| DataFunctionNameHandling Enumeration | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Specifies how name handling should be performed for a custom data function executor.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Column name escaping is deprecated.")] public enum DataFunctionNameHandling
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | EscapeNonAlphanumericCharacters | 0 | Escape all non-alpha numeric characters in the names. |
|   | None | 1 | Send the name as they are defined in the input. |

## Version Information

---

##### 
Supported in: 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)