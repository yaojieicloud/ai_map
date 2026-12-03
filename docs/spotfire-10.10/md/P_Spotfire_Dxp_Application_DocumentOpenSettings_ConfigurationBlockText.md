# DocumentOpenSettingsConfigurationBlockText Property

| DocumentOpenSettingsConfigurationBlockText Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the configuration block text that shall be used to perform an initial configuration of 

            the document after it has been opened. 

            Defaults to the empty string, which means that no configuration will be made.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public string ConfigurationBlockText { get; set; }
```

##### Property Value
Type:String
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If this property is set with a syntactically invalid configuration block. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentOpenSettings Class](T_Spotfire_Dxp_Application_DocumentOpenSettings.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)