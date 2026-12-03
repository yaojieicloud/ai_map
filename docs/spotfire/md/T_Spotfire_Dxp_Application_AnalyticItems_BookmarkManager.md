# BookmarkManager Class

| BookmarkManager Class | Spotfire 15.1 API Reference |
| --- | --- |
Manages the bookmarks in the document and in the library.

            The AnalysisApplication owns an instance of this class and provides it as a service.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.AnalyticItemsBookmarkManagerNamespace:[Spotfire.Dxp.Application.AnalyticItems](N_Spotfire_Dxp_Application_AnalyticItems.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class BookmarkManager : IDisposable, IServiceProvider
```

The BookmarkManager type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Links](P_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_Links.md) | Gets a collection of methods for retrieving analysis and bookmark uris of different types. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddNew(String)](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_AddNew.md) | Adds a new bookmark for the active page. |
|   | [AddNew(String, BookmarkComponentFlags)](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_AddNew_1.md) | Adds a new bookmark for the specified components on the active page. |
|   | [Apply(Guid)](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_Apply_2.md) | Applies the bookmark with the specified id on the current document. |
|   | [Apply(Bookmark)](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_Apply.md) | Applies the specified bookmark to the document. |
|   | [Apply(Bookmark, BookmarkComponentFlags)](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_Apply_1.md) | Applies the components of the specified bookmark to the document. |
|   | [CanApply(Bookmark)](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_CanApply.md) | Determines whether all components of the specified bookmark can be fully applied. |
|   | [CanApply(Bookmark, BookmarkComponentFlags)](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_CanApply_1.md) | Determines whether the specified components of the bookmark can be fully applied. |
|   | [Dispose](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_Dispose.md) | Releases all resources managed by the BookmarkManager. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [GetBookmarks](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_GetBookmarks.md) | Gets all the bookmarks in the document. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetService(Type)](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_GetService.md) | Gets the service of the specified type. |
|   | [GetServiceTService](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_GetService__1.md) | Gets the service of the specified type. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Remove](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_Remove.md) | Removes the specified bookmark from the document. |
|   | [SavePrivateCopy](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_SavePrivateCopy.md) | Saves a private copy of the specified bookmark. |
|   | [Search](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_Search.md) | Gets all bookmarks matching the specified expression. |
|   | [SetName](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_SetName.md) | Sets the name on the specified bookmark. The specified bookmark is removed and a copy of it, with the new name, is returned. |
|   | [SetPublicVisibility](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_SetPublicVisibility.md) | Sets the public visibility on the specified bookmark. The specified bookmark is removed and a copy of it, with the new public visibility value, is returned. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetBookmark](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_TryGetBookmark.md) | Tries to get the bookmark specified by id. |
|   | [Update](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_Update.md) | Updates the specified bookmark to reflect the active page. |
Top
## Events

---

|   | Name | Description |
| --- | --- | --- |
|   | [BookmarksChanged](E_Spotfire_Dxp_Application_AnalyticItems_BookmarkManager_BookmarksChanged.md) | Raised when there are new bookmarks available, or bookmarks have been removed. The event is raised on the application thread. |
Top
## Extension Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [GetServiceTService](M_Spotfire_Dxp_Framework_Services_Extensions_GetService__1.md) | Convenience generic extension method that calls GetService(Type) and casts the result.(Defined by[Extensions](T_Spotfire_Dxp_Framework_Services_Extensions.md).) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.AnalyticItems Namespace](N_Spotfire_Dxp_Application_AnalyticItems.md)