# DocumentOpenSettings Class

| DocumentOpenSettings Class | Spotfire 15.1 API Reference |
| --- | --- |
Provides settings and information used while a 
            document is opened.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.ApplicationDocumentOpenSettingsNamespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)AnalysisApplication.Open(string, DocumentOpenSettings)