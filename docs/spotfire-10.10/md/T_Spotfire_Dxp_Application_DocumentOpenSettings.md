# DocumentOpenSettings Class

| DocumentOpenSettings Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Provides settings and information used while a 
            document is opened.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.ApplicationDocumentOpenSettingsNamespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class DocumentOpenSettings
```

The DocumentOpenSettings type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DocumentOpenSettings](M_Spotfire_Dxp_Application_DocumentOpenSettings__ctor.md) | Initializes a new instance of the DocumentOpenSettings class with the default settings. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AutoConfigure](P_Spotfire_Dxp_Application_DocumentOpenSettings_AutoConfigure.md) | Gets or sets a value indicating whether the document shall be auto-configured after it has been opened. This property is ignored when a DXP file is opened. It only has effect when a document is opened from a data source or a non-DXP file. Defaults to false. |
|   | [AutoCreateFilters](P_Spotfire_Dxp_Application_DocumentOpenSettings_AutoCreateFilters.md) | Gets or sets a value indicating whether to auto-create filters. |
|   | [ConfigurationBlockText](P_Spotfire_Dxp_Application_DocumentOpenSettings_ConfigurationBlockText.md) | Gets or sets the configuration block text that shall be used to perform an initial configuration of the document after it has been opened. Defaults to the empty string, which means that no configuration will be made. |
|   | [EnableUndoRedo](P_Spotfire_Dxp_Application_DocumentOpenSettings_EnableUndoRedo.md) | Gets or sets a value indicating whether undo shall be enabled (true) or turned off (false) after the document has been opened. Defaults to true. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)AnalysisApplication.Open(string, DocumentOpenSettings)