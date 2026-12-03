# LibraryItemMetadataSettings Class

| LibraryItemMetadataSettings Class | Spotfire 15.1 API Reference |
| --- | --- |
Specifies how the metadata of a library item shall be changed.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.LibraryLibraryItemMetadataSettingsNamespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class LibraryItemMetadataSettings
```

The LibraryItemMetadataSettings type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [LibraryItemMetadataSettings](M_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings__ctor.md) | Creates a default metadata specification instance. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings_Description.md) | Gets or sets the description to associate with a library entry. If null, the description is not changed. If this property is set, it overrides any description specified by document properties when the document is saved to the library. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [SetKeywords](M_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings_SetKeywords.md) | Sets the keywords to associate with a library entry. By default the keywords are not changed. The keywords set with this method will override any keywords specified by document properties when the document is saved to the library. |
|   | [SetProperty](M_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings_SetProperty.md) | Adds a custom property that shall be set on the library item. The property value will be updated if it is already set on the library item. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetKeywords](M_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings_TryGetKeywords.md) | Tries to get the keywords previously set by the SetKeywords method. Returns true and assigns the keywordsProperty parameter if the keywords have previously been set. |
|   | [TryGetProperty](M_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings_TryGetProperty.md) | Tries to get the custom property previously set by the SetProperty method. Returns true and assigns the property parameter if the keywords have previously been set. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)