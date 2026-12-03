# DocumentOpenSettingsConfigurationBlockText Property

| DocumentOpenSettingsConfigurationBlockText Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the configuration block text that shall be used to perform an initial configuration of 

            the document after it has been opened. 

            Defaults to the empty string, which means that no configuration will be made.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentOpenSettings Class](T_Spotfire_Dxp_Application_DocumentOpenSettings.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)