# Spotfire.Dxp.Application Namespace

| Spotfire.Dxp.Application Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Applicationnamespace contains classes for basic configuration of an analysis.
The AnalysisApplication holds a reference to the Document.

From the document filters, data and visuals are reached in the related namespaces:Spotfire.Dxp.Application.FiltersSpotfire.Dxp.DataSpotfire.Dxp.Application.Visuals

## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [AnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md) | Represents the currently running TIBCO Spotfire instance. This object can therefore be used to control the running instance, for example open files or replace data. If an analysis file (DXP file) has been opened in the application, an object representing that document is available through Document. |
|   | [AnalysisApplicationExitingEventArgs](T_Spotfire_Dxp_Application_AnalysisApplicationExitingEventArgs.md) | Used as argument to the Exiting event. |
|   | [Bookmark](T_Spotfire_Dxp_Application_Bookmark.md) | Represents a captured bookmark state. |
|   | [BookmarkPropertyNames](T_Spotfire_Dxp_Application_Bookmark_PropertyNames.md) | The property names for Bookmark. |
|   | [BookmarkCollection](T_Spotfire_Dxp_Application_BookmarkCollection.md) | A collection container for bookmarks. |
|   | [BookmarkCollectionPropertyNames](T_Spotfire_Dxp_Application_BookmarkCollection_PropertyNames.md) | The property names for BookmarkCollection. |
|   | [CustomNodes](T_Spotfire_Dxp_Application_CustomNodes.md) | Represents a collection of custom nodes. |
|   | [DetailsOnDemandPanel](T_Spotfire_Dxp_Application_DetailsOnDemandPanel.md) | Represents the panel where the details-on-demand table is displayed. |
|   | [DetailsOnDemandPanelPropertyNames](T_Spotfire_Dxp_Application_DetailsOnDemandPanel_PropertyNames.md) | Contains property name constants for the public properties of DetailsOnDemandPanel. |
|   | [Document](T_Spotfire_Dxp_Application_Document.md) | A document opened in a running instance of TIBCO Spotfire is referred to as an Analysis Document. The document not only contains a series of metadata information (see DocumentMetadata), but it also contains references to the data itself (see DataManager), and to various other components being part of the document, such as pages, filterings, bookmarks, etc. As soon as data has been opened in TIBCO Spotfire, an instance of this class can be accessed through the Document property of the AnalysisApplication. This is regardless of whether the data was opened through the user interface or programmatically. Hence, new instances of this class cannot be created through calls to the constructor. When a document is opened in TIBCO Spotfire using the user interface, the document will be automatically configured to be ready for use. This includes creation of a new page and adding a default visualization to that page. When opening a document through the API, however, it is empty. To achieve the same result as opening the document through the user interface, a call to the AutoConfigure method must be made. |
|   | [DocumentPropertyNames](T_Spotfire_Dxp_Application_Document_PropertyNames.md) | Contains property name constants for the public properties of Document. |
|   | [DocumentChangedEventArgs](T_Spotfire_Dxp_Application_DocumentChangedEventArgs.md) | Used as argument to the DocumentChanged event. |
|   | [DocumentCompatibility](T_Spotfire_Dxp_Application_DocumentCompatibility.md) | Represents settings for compatibility with older versions. |
|   | [DocumentCompatibilityPropertyNames](T_Spotfire_Dxp_Application_DocumentCompatibility_PropertyNames.md) | Contains property name constants for the public properties of DocumentCompatibility. |
|   | [DocumentMetadata](T_Spotfire_Dxp_Application_DocumentMetadata.md) | Provides access to metadata for the currently opened Document. |
|   | [DocumentOpenSettings](T_Spotfire_Dxp_Application_DocumentOpenSettings.md) | Provides settings and information used while a document is opened. |
|   | [DocumentProperties](T_Spotfire_Dxp_Application_DocumentProperties.md) | Provides access to the document properties in the document. |
|   | [DocumentPropertiesDefaultProperties](T_Spotfire_Dxp_Application_DocumentProperties_DefaultProperties.md) | Contains predefined name constants for the default document properties. |
|   | [DocumentPropertiesPropertyNames](T_Spotfire_Dxp_Application_DocumentProperties_PropertyNames.md) | Contains property name constants for the public properties of DocumentProperties. |
|   | [DocumentSaveSettings](T_Spotfire_Dxp_Application_DocumentSaveSettings.md) | The DocumentSaveSettings class provides settings and information used when a document is saved. |
|   | [HttpContent](T_Spotfire_Dxp_Application_HttpContent.md) | Represents content that can be served by a web server via HTTP. |
|   | [ImageCollection](T_Spotfire_Dxp_Application_ImageCollection.md) | Represents a collection of images stored in the document. |
|   | [ImageCollectionPropertyNames](T_Spotfire_Dxp_Application_ImageCollection_PropertyNames.md) | Contains property name constants for the public properties of ImageCollection. |
|   | [MenuCategory](T_Spotfire_Dxp_Application_MenuCategory.md) | Describes what menu category a Tool belongs to. |
|   | [Page](T_Spotfire_Dxp_Application_Page.md) | A page contains visuals and panels. |
|   | [PagePropertyNames](T_Spotfire_Dxp_Application_Page_PropertyNames.md) | Contains property name constants for the public properties of Page. |
|   | [PageCollection](T_Spotfire_Dxp_Application_PageCollection.md) | A collection of visual pages in an analysis document. Note that new instances of this class cannot be created. The one and only instance is accessed through the Pages property of the Document class. The instance of this class can be used directly either to enumerate or to modify the visual pages in the document, that is, add new pages, remove pages, move pages, etc. |
|   | [PageCollectionPropertyNames](T_Spotfire_Dxp_Application_PageCollection_PropertyNames.md) | Contains property name constants for the public properties of PageCollection. |
|   | [Panel](T_Spotfire_Dxp_Application_Panel.md) | Base class for panels placed at the sides or at the bottom of the application. |
|   | [PanelPropertyNames](T_Spotfire_Dxp_Application_Panel_PropertyNames.md) | Contains property name constants for the public properties of Panel. |
|   | [PanelCollection](T_Spotfire_Dxp_Application_PanelCollection.md) | A collection of Panels. |
|   | [PanelCollectionPropertyNames](T_Spotfire_Dxp_Application_PanelCollection_PropertyNames.md) | Contains property name constants for the public properties of PanelCollection. |
|   | [PanelTypeIdentifiers](T_Spotfire_Dxp_Application_PanelTypeIdentifiers.md) | Defines the type identifiers for built-in panels. |
|   | [ShareToolTContext](T_Spotfire_Dxp_Application_ShareTool_1.md) | This is the base class for creating share tools. It provides the ability to perform asynchronous prompting. |
|   | [ShareToolExecutionContext](T_Spotfire_Dxp_Application_ShareToolExecutionContext.md) | Represents a share tool execution context. This is a marker class for share tools. |
|   | [StyleElement](T_Spotfire_Dxp_Application_StyleElement.md) | Represents a stylable element in the user interface. |
|   | [TagPanel](T_Spotfire_Dxp_Application_TagPanel.md) | The Panel for the Tag Panel. |
|   | [Tool](T_Spotfire_Dxp_Application_Tool.md) | This is the base class for tools, that is, functionality available through the tools menu and on various context menus. A tool can be launched by calling its Execute(TContext) method. The ContextType property determines the type of context object the tool expects in the Execute(TContext) method call. For example, a tool with a ContextType of Page would expect a page (typically the ActivePageReference) to be passed to it. Tools can belong to different categories. The category might affect where the tool is rendered in the TIBCO Spotfire user interface. However, the category and the context of a tool are not interconnected. That is, two different tools may share the same context but have different categories. Tools are accessed via the Toolbox. |
|   | [ToolTContext](T_Spotfire_Dxp_Application_Tool_1.md) | This is a generic base class for tools. This class cannot be extended directly, instead refer to CustomToolTContext, |
|   | [Toolbox](T_Spotfire_Dxp_Application_Toolbox.md) | Contains the tools available to the application. |
|   | [Visual](T_Spotfire_Dxp_Application_Visual.md) | This class represents either a visualization or a text area. |
|   | [VisualPropertyNames](T_Spotfire_Dxp_Application_Visual_PropertyNames.md) | Contains property name constants for the public properties of Visual. |
|   | [VisualCollection](T_Spotfire_Dxp_Application_VisualCollection.md) | A collection of Visual objects. |
|   | [VisualCollectionPropertyNames](T_Spotfire_Dxp_Application_VisualCollection_PropertyNames.md) | Contains property name constants for the public properties of VisualCollection. |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [BookmarkComponentFlags](T_Spotfire_Dxp_Application_BookmarkComponentFlags.md) | Specifies the components to use when capturing a bookmark. |
|   | [PageNavigationMode](T_Spotfire_Dxp_Application_PageNavigationMode.md) | Used to specify the current navigation mode. |
|   | [ToolCategory](T_Spotfire_Dxp_Application_ToolCategory.md) | Obsolete.Describes what category a Tool belongs to. |
