# PathUtilitiesGetTempFileName Method

| PathUtilitiesGetTempFileName Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a uniquely named, zero-byte temporary file on disk and 

            returns the full path of that file.Namespace:[Spotfire.Dxp.Framework](N_Spotfire_Dxp_Framework.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static string GetTempFileName()
```

##### Return Value
Type:StringAStringcontaining the full path

            of the temporary file.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| IOException | If an IO exception occurs. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PathUtilities Class](T_Spotfire_Dxp_Framework_PathUtilities.md)[Spotfire.Dxp.Framework Namespace](N_Spotfire_Dxp_Framework.md)