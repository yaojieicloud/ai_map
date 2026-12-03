# DocumentView Class

| DocumentView Class | Spotfire 15.1 API Reference |
| --- | --- |
This class is used to control which view of the document that is used when getting and settings properties of the document model.
            A document has multiple views if the user has opened multiple browser tabs for the document in the web client, or if a javascript mashup uses
            multiple views.
Each view of the document can have different values for active page, active visualization, active data table, active marking, and active filtering selection. The value of these properties depends on the currently active view of the document. This class provides the API for getting and setting the current view of the document. We will refer to these properties as view properties.

The current document view is stored in a thread static variable and is thus associated with the current thread.

## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.DocumentModelDocumentViewNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class DocumentView
```

The DocumentView type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Current](P_Spotfire_Dxp_Framework_DocumentModel_DocumentView_Current.md) | Gets the view of the document that is currently associated with the current thread. The current view of the document determines the value of the properties for active page, active visualization, active data table, active marking, and active filtering selection. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [BeginUse](M_Spotfire_Dxp_Framework_DocumentModel_DocumentView_BeginUse.md) | Sets the specifed document view as the current view of the document for the current thread. The current view of the document determines the value of the properties for active page, active visualization, active data table, active marking, and active filtering selection. This method returns a handle that must be disposed. The current document view will be restored when the handle is disposed. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [ForEach](M_Spotfire_Dxp_Framework_DocumentModel_DocumentView_ForEach.md) | Executes the specified action for each view of the document. |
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
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)