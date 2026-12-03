# PathUtilitiesGetTempFileName Method

| PathUtilitiesGetTempFileName Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a uniquely named, zero-byte temporary file on disk and 

            returns the full path of that file.Namespace:[Spotfire.Dxp.Framework](N_Spotfire_Dxp_Framework.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PathUtilities Class](T_Spotfire_Dxp_Framework_PathUtilities.md)[Spotfire.Dxp.Framework Namespace](N_Spotfire_Dxp_Framework.md)