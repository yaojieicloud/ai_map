# PathUtilitiesGetTempFileName Method

| PathUtilitiesGetTempFileName Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a uniquely named, zero-byte temporary file on disk and 

            returns the full path of that file.Namespace:[Spotfire.Dxp.Framework](N_Spotfire_Dxp_Framework.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PathUtilities Class](T_Spotfire_Dxp_Framework_PathUtilities.md)[Spotfire.Dxp.Framework Namespace](N_Spotfire_Dxp_Framework.md)