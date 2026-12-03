# DocumentOpenSettingsConfigurationBlockText Property

| DocumentOpenSettingsConfigurationBlockText Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the configuration block text that shall be used to perform an initial configuration of 

            the document after it has been opened. 

            Defaults to the empty string, which means that no configuration will be made.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentOpenSettings Class](T_Spotfire_Dxp_Application_DocumentOpenSettings.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)