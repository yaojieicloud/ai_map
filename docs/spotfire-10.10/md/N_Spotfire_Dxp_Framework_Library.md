# Spotfire.Dxp.Framework.Library Namespace

| Spotfire.Dxp.Framework.Library Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Framework.Librarynamespace contains exceptions thrown when saving to and loading from the library.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | Exceptions thrown for errors encountered at Library service communications. |
|   | [LibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md) | Represents an item in the library. |
|   | [LibraryItemCollection](T_Spotfire_Dxp_Framework_Library_LibraryItemCollection.md) | Represents a collection of items. |
|   | [LibraryItemMetadataSettings](T_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings.md) | Specifies how the metadata of a library item shall be changed. |
|   | [LibraryItemProperty](T_Spotfire_Dxp_Framework_Library_LibraryItemProperty.md) | Represents a property of a library item. |
|   | [LibraryItemPropertyCollection](T_Spotfire_Dxp_Framework_Library_LibraryItemPropertyCollection.md) | Holds a collection of library item properties. |
|   | [LibraryItemRetrievalOption](T_Spotfire_Dxp_Framework_Library_LibraryItemRetrievalOption.md) | Describes a metadata kind that shall be retrieved from the library when it is queried. |
|   | [LibraryItemSignature](T_Spotfire_Dxp_Framework_Library_LibraryItemSignature.md) | Identifies an item in the library. Provides access to the subset of the metadata associated with the item that can be used to find the item in the library. |
|   | [LibraryItemType](T_Spotfire_Dxp_Framework_Library_LibraryItemType.md) | Represent the type of a library item. |
|   | [LibraryLinks](T_Spotfire_Dxp_Framework_Library_LibraryLinks.md) | Declares methods for retrieving links of different types for a library item. If the resulting link should contain the path to the library item use Uri.AbsoluteUri on the resulting uri for a correct string representation for http or https related links in order to comply with different browsers and systems and Uri.ToString() for TIBCO Spotfire uri. See RFC 3986 and related discussions. |
|   | [LibraryLinksOption](T_Spotfire_Dxp_Framework_Library_LibraryLinksOption.md) | Options that are used to specified the format for links to library items. |
|   | [LibraryManager](T_Spotfire_Dxp_Framework_Library_LibraryManager.md) | Provides access to the TIBCO Spotfire library. An instance of this class is available as a service on the user level. |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [LibraryExceptionFaultCode](T_Spotfire_Dxp_Framework_Library_LibraryExceptionFaultCode.md) | Fault codes for LibraryExceptions. |
|   | [LibraryManagerConflictResolution](T_Spotfire_Dxp_Framework_Library_LibraryManager_ConflictResolution.md) | When copying or moving library items to a new folder how should any conflict be resolved. |
